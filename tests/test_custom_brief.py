import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CustomBriefTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.site = self.directory / "site"
        self.data = json.loads((ROOT / "src/brief.json").read_text())
        self.brief = self.directory / "brief.json"

    def cli(self, command, *args, ok=True):
        self.brief.write_text(json.dumps(self.data))
        result = subprocess.run(
            [sys.executable, str(ROOT / "harness.py"), command, "--brief", str(self.brief), *args],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stderr

    def test_rebuild_retires_only_generated_files_of_removed_system(self):
        self.cli("build", "--out", self.site)
        removed = self.site / "preview/pebble"
        legacy_board = (removed / "board.html").read_text()
        (removed / "board.html").write_text(legacy_board.replace('<meta name="generator" content="Formroom">', ""))
        (removed / "notes.md").write_text("보드 검토 메모")
        manual = self.site / "preview/work-in-progress"
        manual.mkdir()
        (manual / "board.html").write_text("<h1>직접 작성한 시안</h1>")

        self.data["systems"] = ["folio", "signal"]
        # Simulate a site already rebuilt with the previous CLI, whose check passed.
        other = self.directory / "fresh"
        self.cli("build", "--out", other)
        for path in other.rglob("*"):
            if path.is_file():
                (self.site / path.relative_to(other)).write_bytes(path.read_bytes())
        self.assertIn("pebble", self.cli("check", "--out", self.site, ok=False))
        self.cli("build", "--out", self.site)
        self.cli("build", "--out", self.site)
        self.cli("check", "--out", self.site)
        self.assertEqual(list(removed.iterdir()), [removed / "notes.md"])
        self.assertEqual((manual / "board.html").read_text(), "<h1>직접 작성한 시안</h1>")

    def test_design_samples_follow_items_including_empty_list(self):
        self.data["task"] = "기록을 검색하고 <점검> 결과를 등록한다."
        self.data["items"] = [{"title": "현장 <점검>", "category": "Q&A"}]
        for items, count, title, category in [
            (self.data["items"], 1, "현장 &lt;점검&gt;", "Q&amp;A"),
            ([], 0, "자료 제목", "메모"),
        ]:
            with self.subTest(count=count):
                self.data["items"] = items
                self.cli("build", "--out", self.site)
                board = (self.site / "preview/folio/board.html").read_text()
                preview = (self.site / "preview/folio/index.html").read_text()
                self.assertIn("기록을 검색하고 &lt;점검&gt; 결과를 등록한다.", board)
                self.assertIn(f"<strong>{count}</strong>", board)
                self.assertIn(f'<strong id="total">{count}</strong>', preview)
                self.assertIn(f'class="item-type type-sample">{title}</span>', board)
                self.assertIn(f'class="filter example selected">{category}</span>', board)

    def test_research_tracks_current_selection_in_html_and_report(self):
        self.data["systems"] = ["signal", "pebble"]
        self.cli("build", "--out", self.site)
        for name in ("index.html", "docs/research.md"):
            content = (self.site / name).read_text()
            self.assertNotIn("Flow는", content)
            self.assertIn("Pebble은", content)
            self.assertIn("Signal은", content)
            self.assertIn("GOV.UK", content)
