# 외부 디자인 시스템 조사

비교 과업 · 읽을 자료를 찾고 새 자료를 등록한다.

## 토스 디자인 시스템

ListRow는 왼쪽 에셋과 본문 텍스트를 조합한다. 주제목과 보조 텍스트의 줄 수와 역할을 정할 수 있다.

**제품 적용** · Flow는 각 기록에 아이콘, 제목, 분류를 같은 순서로 둔다. 상단에는 저장 개수와 추가 버튼을 배치했다.

[공식 문서](https://tossmini-docs.toss.im/tds-mobile/components/ListRow/list-row-components/)

## 코드잇 디자인 시스템

Foundation과 Component를 나눠 공개하고, 같은 원칙 안에서 개별 화면에 맞는 표현을 허용한다.

**제품 적용** · Pebble은 주제 칩과 카드가 같은 색상 역할과 간격 토큰을 공유한다. 칩으로 자료를 좁히면 카드 배치가 다시 정렬된다.

[공식 문서](https://design.codeit.com)

## SOCAR FRAME

쏘카는 디자인 도구에 있던 UI 규칙을 개발 컴포넌트로 옮기는 과정에서 라이트·다크 모드를 함께 설계했다.

**제품 적용** · Signal은 같은 검색·등록 마크업에 어두운 표면, 입력 테두리, 선택 상태, 키보드 초점 토큰을 적용한다. 디자인 보드의 상태 견본에도 제품 화면과 같은 컴포넌트 CSS를 적용한다.

[공식 문서](https://tech.socar.kr/design/2020/06/23/socar-design-system-01)

## IBM Carbon

테마가 바뀌어도 토큰의 역할과 이름을 유지하고 각 역할에 맞는 값을 교체한다.

**제품 적용** · 각 시안이 ink, accent, focus 등 같은 토큰 이름을 쓴다. 개발자는 버튼의 CSS를 유지한 채 토큰 파일을 바꿀 수 있다.

[공식 문서](https://www.carbondesignsystem.com/building-blocks/foundations/themes/overview)

## KRDS

한글 본문에 읽기 쉬운 고딕 계열을 권장하고, 역할별 글자 크기와 상대 단위의 줄 간격을 정의한다.

**제품 적용** · 각 시안의 본문은 Pretendard 1rem과 줄 간격 1.6을 사용한다. 제목과 분류의 위계는 크기와 굵기로 만든다.

[공식 문서](https://www.krds.go.kr/html/site/style/style_03.html)

## GOV.UK Design System

제출 오류를 요약한 영역으로 초점을 옮긴다. 같은 오류 문구를 입력 옆에 두고 요약에서 해당 입력으로 연결한다.

**제품 적용** · 빈 자료 제목을 제출하면 오류 요약에 초점이 간다. 링크로 제목 칸에 이동하고 입력을 수정해 다시 제출할 수 있다.

[공식 문서](https://design-system.service.gov.uk/components/error-summary/)

## 시안 비교 기준

같은 자료 제목을 찾고 새 항목을 등록해 봅니다. 긴 한글 제목을 읽을 때, 목록을 빠르게 훑을 때, 작은 화면에서 한 항목씩 탐색할 때의 차이를 비교합니다.
각 방향의 적합성은 설계 가설입니다. 최종 선택에는 실제 제품의 대표 과업을 사용합니다.
