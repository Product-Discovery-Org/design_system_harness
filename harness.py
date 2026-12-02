#!/usr/bin/env python3
"""Build, verify and hand off the HTML design system collection."""
import argparse
import html
import json
import re
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
esc = html.escape


def directions(brief):
    keys = brief["systems"]
    if not isinstance(keys, list) or len(keys) not in (2, 3) or any(
        not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", key) for key in keys
    ) or len(set(keys)) != len(keys):
        raise ValueError("brief.systems에 서로 다른 시안 ID를 2~3개 지정하세요.")
    return keys


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def render(template, **values):
    source = (SRC / template).read_text(encoding="utf-8")
    return re.sub(r"@@([A-Z]+)@@", lambda match: values[match[1]], source)


def elements(tag, values):
    return "".join(f"<{tag}>{esc(value)}</{tag}>" for value in values)


def starter(system_id, system, brief):
    tokens = system["tokens"]
    variables = "".join(f"  --{key}: {value};\n" for key, value in tokens.items())
    items = brief["items"]
    categories = list(dict.fromkeys([item["category"] for item in items] + ["메모"]))
    filters = '<button type="button" class="filter" aria-pressed="true">전체</button>' + "".join(
        f'<button type="button" class="filter" data-category="{esc(category)}" aria-pressed="false">{esc(category)}</button>'
        for category in categories
    )
    rows = "".join(
        f'<li class="item"><strong>{esc(item["title"])}</strong> '
        f'<span class="category">{esc(item["category"])}</span></li>\n' for item in items
    )
    guide = f"""# {system['name']} 개발 스타터

{system['description']}

- 대상 서비스 · {brief['project']}
- 사용자 · {brief['audience']}
- 과업 · {brief['task']}
- 적합한 상황 · {system['fit']}
- 선택 시 고려할 점 · {system['tradeoff']}

index.html을 브라우저에서 열면 자료 검색과 등록을 시연할 수 있습니다. 등록한 데이터는 현재 페이지를 열어 둔 동안 유지됩니다.

## 제품에 적용

1. 동봉된 assets 디렉터리에는 Pretendard v1.3.9와 SIL OFL 라이선스가 있습니다. CSS와 같은 위치에 디렉터리를 둡니다. tokens.css와 components.css를 순서대로 불러옵니다. 토큰 원본은 tokens.json입니다. CSS를 배포할 때 두 표현의 값을 함께 관리하세요.
2. index.html에서 목록, 입력, 선택, 버튼 또는 오류 요약의 마크업을 가져옵니다. 각 입력의 label, 오류 설명의 id 연결과 상태 알림 영역을 유지하세요.
3. app.js의 분류·검색·등록 대화상자 핸들러에 실제 데이터 소스를 연결하세요. 등록 성공 뒤 목록과 상태 알림을 갱신합니다.
4. 모바일에서 긴 제목을 검색하고, 빈 제목 제출 → 오류 링크 → 수정 → 재제출을 키보드로 확인하세요.
"""
    files = {
        "index.html": render("starter.html", NAME=esc(system["name"]), PROJECT=esc(brief["project"]),
                             ITEMS=rows, TOTAL=str(len(items)), FILTERS=filters, OPTIONS=elements("option", categories)),
        "tokens.json": json.dumps(tokens, ensure_ascii=False, indent=2) + "\n",
        "tokens.css": ":root {\n" + variables + "}\n",
        "components.css": (SRC / "components.css").read_text() + (SRC / "systems" / f"{system_id}.css").read_text(),
        "app.js": (SRC / "app.js").read_text(),
        "README.md": guide,
    }
    return {name: content.encode() for name, content in files.items()} | font_assets()


def font_assets():
    return {f"assets/{name}": (SRC / "fonts" / name).read_bytes()
            for name in ("PretendardVariable.woff2", "OFL.txt")}


def board(key, systems, brief):
    system = systems[key]
    tokens = system["tokens"]
    siblings = []
    for target, other in systems.items():
        current = ' aria-current="page"' if target == key else ""
        siblings.append(f'<a href="../{target}/board.html"{current}>{esc(other["name"])}</a>')
    roles = {"canvas": "화면 배경", "surface": "콘텐츠 표면", "ink": "본문", "muted": "보조 텍스트",
             "accent": "주 동작", "on-accent": "주 동작 위 텍스트", "hover": "버튼 호버", "focus": "키보드 초점",
             "tint": "선택 배경", "tint-ink": "선택 텍스트", "control-line": "입력 테두리", "line": "구분선", "error": "입력 오류"}
    colors = "".join(f'<div class="swatch"><i style="background:var(--{role})"></i><b>{label}</b>'
                     f'<small>{esc(tokens[role].upper())} · {role}</small></div>' for role, label in roles.items())
    metrics = []
    for role, label, dimension in [
        ("space-unit", "기본 간격", "width:var(--space-unit);height:2rem"),
        ("row-space", "항목 세로 여백", "height:var(--row-space);width:3rem"),
        ("radius", "패널 모서리", "border-radius:var(--radius);width:4rem;height:2.9rem"),
        ("field-radius", "입력 모서리", "border-radius:var(--field-radius);width:4rem;height:2.9rem"),
        ("control-height", "입력 최소 높이", "height:var(--control-height);width:4rem")]:
        metrics.append(f'<div class="metric"><div class="metric-figure"><i style="{dimension}"></i></div>'
                       f'<b>{label}</b><small>{esc(tokens[role])} · {role}</small></div>')
    items = brief["items"]
    example = items[0] if items else {"title": "자료 제목", "category": "메모"}
    return render("board.html", NAME=esc(system["name"]), KIND=esc(system["kind"]), FIT=esc(system["fit"]),
                  DESCRIPTION=esc(system["description"]), TRADEOFF=esc(system["tradeoff"]), PROJECT=esc(brief["project"]),
                  TASK=esc(brief["task"]), TOTAL=str(len(items)), ITEM=esc(example["title"]), CATEGORY=esc(example["category"]),
                  SIBLINGS="".join(siblings), COLORS=colors, METRICS="".join(metrics))


def gallery(systems, research, project):
    cards = []
    for key, system in systems.items():
        name, kind, fit = (esc(system[field]) for field in ("name", "kind", "fit"))
        cards.append(f"""<div class="card-shell"><div class="art {key}" inert aria-hidden="true">
<iframe tabindex="-1" title="{name} 축소 화면" src="preview/{key}/index.html"></iframe></div>
<a class="card" data-system="{key}" href="preview/{key}/board.html"><div class="card-head"><h3>{name}</h3><b aria-hidden="true">↗</b></div>
<p>{kind} · {fit}</p></a></div>""")
    references = "".join(f'<div class="research-row"><a href="{esc(row["url"])}">{esc(row["name"])} ↗</a>'
                         f'<p>{esc(row["finding"])} {esc(row["use"])}</p></div>' for row in research)
    return render("gallery.html", PROJECT=esc(project), CARDS="\n".join(cards),
                  RESEARCH=references, COUNT={2: "두 가지", 3: "세 가지"}[len(systems)])


def luminance(color):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
    return sum(v * weight for v, weight in zip(linear, (.2126, .7152, .0722)))


def validate(system_id, files, tokens):
    css = (files["tokens.css"] + files["components.css"]).decode()
    missing = set(re.findall(r"var\(--([\w-]+)\)", css)) - tokens.keys()
    if missing:
        raise ValueError(f"{system_id}: 정의되지 않은 토큰 {sorted(missing)}")
    pairs = [(fg, bg, 4.5) for fg in ("ink", "muted", "error") for bg in ("canvas", "surface")]
    pairs += [("on-accent", bg, 4.5) for bg in ("accent", "hover")]
    pairs += [(fg, bg, 3) for fg in ("focus", "control-line") for bg in ("canvas", "surface")]
    pairs.append(("tint-ink", "tint", 4.5))
    for fg, bg, minimum in pairs:
        low, high = sorted([luminance(tokens[fg]), luminance(tokens[bg])])
        ratio = (high + .05) / (low + .05)
        if ratio < minimum:
            raise ValueError(f"{system_id}: {fg}/{bg} 대비 {ratio:.2f}, 기준 {minimum}")


def outputs(brief):
    systems = {key: read_json(SRC / "systems" / f"{key}.json") for key in directions(brief)}
    research = [row for row in read_json(SRC / "research.json")
                if "system" not in row or row["system"] in systems]
    result = {"index.html": gallery(systems, research, brief["project"]).encode(), "gallery.css": (SRC / "gallery.css").read_bytes()}
    result.update({name: (SRC / name).read_bytes() for name in ("board.css", "board.js")})
    result.update(font_assets())
    notes = ["# 외부 디자인 시스템 조사", "", f"비교 과업 · {brief['task']}", ""]
    for row in research:
        notes.extend([f"## {row['name']}", "", row["finding"], "",
                      f"**제품 적용** · {row['use']}", "", f"[공식 문서]({row['url']})", ""])
    notes.extend(["## 시안 비교 기준", "",
                  "같은 자료 제목을 찾고 새 항목을 등록해 봅니다. 긴 한글 제목을 읽을 때, 목록을 빠르게 훑을 때, 작은 화면에서 한 항목씩 탐색할 때의 차이를 비교합니다.",
                  "각 방향의 적합성은 설계 가설입니다. 최종 선택에는 실제 제품의 대표 과업을 사용합니다.", ""])
    result["docs/research.md"] = "\n".join(notes).encode()
    for key, system in systems.items():
        files = starter(key, system, brief)
        validate(key, files, system["tokens"])
        for name, content in files.items():
            result[f"preview/{key}/{name}"] = content
        result[f"preview/{key}/board.html"] = board(key, systems, brief).encode()
    return result


def export(args, brief):
    if args.system not in directions(brief):
        raise ValueError("현재 브리프의 시스템 중 하나를 선택하세요.")
    if args.out.exists():
        raise ValueError(f"출력 경로가 이미 있습니다: {args.out}")
    if not args.reason.strip():
        raise ValueError("선택한 이유를 입력해 주세요.")
    system = read_json(SRC / "systems" / f"{args.system}.json")
    files = starter(args.system, system, brief)
    validate(args.system, files, system["tokens"])
    decision = {"project": brief["project"], "system": args.system, "reason": args.reason}
    files["selection.json"] = (json.dumps(decision, ensure_ascii=False, indent=2) + "\n").encode()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.out.parent) as tmp:
        staged = Path(tmp) / "starter"
        staged.mkdir()
        for name, content in files.items():
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        staged.rename(args.out)
    print(args.out.resolve())


def retired_boards(out, selected):
    preview = out / "preview"
    if preview.is_symlink():
        return  # Do not remove files through a linked preview directory.
    for board_file in sorted(preview.glob("*/board.html")):
        directory = board_file.parent
        if directory.name in selected or directory.is_symlink() or board_file.is_symlink() or not board_file.is_file():
            continue
        markup = board_file.read_bytes()
        # Existing boards shipped before the generator marker have this masthead.
        legacy = (b'<div class="board-shell">' in markup
                  and 'class="home" href="../../index.html">← Formroom</a>'.encode() in markup)
        if b'<meta name="generator" content="Formroom">' in markup or legacy:
            yield board_file


def remove_retired_board(board_file, generated_names):
    directory = board_file.parent
    for name in generated_names:
        target = directory / name
        if target != board_file and not target.parent.is_symlink() and (target.is_file() or target.is_symlink()):
            target.unlink()
    # Remove the ownership marker last so an interrupted cleanup can be retried.
    board_file.unlink()
    for folder in (directory / "assets", directory):
        if not folder.is_symlink() and folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("build", "check", "export"):
        sub = commands.add_parser(command)
        sub.add_argument("--brief", type=Path, default=SRC / "brief.json")
        if command == "export":
            sub.add_argument("system")
            sub.add_argument("--reason", required=True)
            sub.add_argument("--out", type=Path, required=True)
        else:
            sub.add_argument("--out", type=Path, default=ROOT)
    args = parser.parse_args()
    brief = read_json(args.brief)
    if args.command == "export":
        export(args, brief)
        return
    rendered = outputs(brief)
    retired = list(retired_boards(args.out, brief["systems"]))
    if args.command == "check" and retired:
        raise ValueError("제외한 시안이 남아 있습니다: " + ", ".join(path.parent.name for path in retired))
    for name, content in rendered.items():
        path = args.out / name
        if args.command == "check":
            if not path.is_file() or path.read_bytes() != content:
                raise ValueError(f"생성본을 갱신하세요: {name}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    if retired:
        # Each system has the same generated file layout. Keep other user files.
        prefix = f"preview/{brief['systems'][0]}/"
        generated_names = [name[len(prefix):] for name in rendered if name.startswith(prefix)]
        for board_file in retired:
            remove_retired_board(board_file, generated_names)
    print(f"{args.command} OK · {len(directions(brief))} systems")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError) as error:
        sys.exit(str(error))
