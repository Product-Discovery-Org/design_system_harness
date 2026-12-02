# Formroom · 디자인 시스템 하네스

외부 디자인 시스템에서 설계 원칙을 조사하고, 같은 제품 과업을 2~3개의 HTML 시안으로 비교한 뒤 선택한 디자인을 개발 코드로 가져갑니다. 브라우저에서 바로 열 수 있고 Figma나 프런트엔드 빌드 도구가 필요하지 않습니다.

![같은 팀 자료함 과업을 세 디자인 시스템으로 구현한 화면](docs/systems.png)

## 세 시안 비교하기

이 저장소를 내려받아 루트의 **[index.html](index.html)** 을 브라우저에서 엽니다. 시안 카드를 누르면 분류 필터, 자료 검색, 빈 결과, 등록 대화상자, 오류 복구를 직접 비교할 수 있습니다. **이 시안의 개발 ZIP 받기**를 누르면 미리보기와 같은 HTML, CSS, JS, 토큰 JSON, 사용 가이드가 들어 있습니다.

| 시안 | 어울리는 과업 | 화면에서 비교할 점 | 스타터 |
|---|---|---|---|
| Flow | 모바일에서 현황을 확인하고 자료 추가하기 | 큰 수량, 파란 주 동작, 아이콘 옆 두 줄 목록 | [ZIP](downloads/folio.zip) |
| Signal | 운영 기록을 빠르게 훑기 | 차콜색 작업면, 번호·제목·분류 열, 민트색 선택 상태 | [ZIP](downloads/signal.zip) |
| Pebble | 독립적인 항목을 탐색하기 | 라벤더 요약 영역, 주제 필터, 분류를 먼저 표시하는 카드 | [ZIP](downloads/pebble.zip) |

Flow는 종전 Folio를 개편한 시안입니다. 기존 브리프와 다운로드 링크를 위해 CLI ID는 `folio`를 유지합니다.

예시 제품은 소규모 제품 팀의 자료함입니다. 세 시안에서 검색 조건과 자료는 같고, 등록한 항목은 페이지를 다시 열면 초기화됩니다. 제품별 선택은 열려 있습니다.

## 다음 제품에 쓰기

Python 3.9 이상과 표준 라이브러리로 실행합니다. CLI에서 선택하면 개발 파일에 결정 기록도 함께 생성됩니다.

```sh
python3 harness.py build
python3 harness.py check
# 선택이 끝난 뒤의 사용 예시
python3 harness.py export signal --reason "기록 여러 건을 한 화면에서 비교한다" --out ./my-starter
```

새 브리프는 [src/brief.json](src/brief.json)을 복사해 사용자, 프로젝트 이름, 실제 과업, 샘플 자료, 비교할 시스템 ID 2~3개를 바꿉니다. 아래 명령에서 my-brief.json은 복사해 편집한 파일입니다.

```sh
python3 harness.py build --brief my-brief.json --out ./my-comparison
python3 harness.py check --brief my-brief.json --out ./my-comparison
python3 harness.py export folio --brief my-brief.json --reason "모바일에서 현황과 다음 행동이 먼저 보여야 한다" --out ./my-folio
```

build는 비교 화면과 ZIP을 생성합니다. check는 토큰 참조와 주요 색상 쌍의 대비를 검사하고 생성본이 소스와 일치하는지 확인합니다. export는 새 디렉터리에 선택한 시스템만 내보냅니다. 제품 과업 자체를 바꿀 때 사용할 절차는 [하네스 실행 지침](AGENTS.md)에 있습니다.

## 설계 근거와 편집 위치

- [외부 디자인 시스템 조사](docs/research.md)에서 공식 문서의 원칙과 이 프로젝트에 적용한 결정을 확인합니다.
- [시스템 정의](src/systems)에서 역할별 색, 서체, 간격, 입력 높이, 모서리와 시안별 배치를 편집합니다.
- [공통 컴포넌트](src/components.css), [화면 마크업](src/starter.html), [상호작용](src/app.js)을 수정한 뒤 build를 실행하면 미리보기와 ZIP에 함께 반영됩니다.
- 각 스타터의 README에는 제품에 옮길 마크업, 유지할 접근성 속성, 실제 데이터 소스를 연결할 위치가 있습니다. 세 시안과 비교 화면에는 [Pretendard v1.3.9](https://github.com/orioncactus/pretendard/releases/tag/v1.3.9) 가변 웹폰트를 포함했습니다. 개발 ZIP의 assets 폴더에 원본 폰트와 [SIL Open Font License](src/fonts/OFL.txt)가 함께 들어갑니다.
