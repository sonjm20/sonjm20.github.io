---
name: 보거스쌤의 수업놀이터 — Design System
description: 모눈종이 위에 실제 놀이 사진과 손그림을 배치한 초등 수업 자료실
adaptedFrom: "Basecamp Analysis — getdesign.md"
analyzedBy: getdesign.md
source: "https://getdesign.md/basecamp/design-md"
license: "getdesign.md License — https://getdesign.md/license"
# 위 세 줄은 원본 분석 출처 표기이므로 지우지 말 것.
# 이 파일은 위 분석을 '보거스쌤의 수업놀이터'(sonjm20.github.io)에 맞게 다시 쓴 것으로,
# 색·글꼴·컴포넌트는 이 사이트 기준으로 새로 정의했다.
---

## 수업놀이터의 화면 구성

수업을 준비하는 선생님이 교과, 학년, 준비물에 맞춰 놀이를 고르는 자료실입니다. 첫 화면의 검색창에서 교과나 제목을 입력할 수 있고, 여러 조건은 필터에서 함께 선택합니다.

- 표지에는 모눈종이, 종이비행기, 종이테이프와 실제 활동 사진을 씁니다. 작은 사진은 둘리와보거스TV의 종이팽이 사진이며 누르면 영상 목록으로 이동합니다.
- 제목과 로고에는 주아체, 자료 제목과 설명에는 프리텐다드를 씁니다. 색과 간격을 조정할 때는 playground.css에서 변수를 먼저 확인합니다.
- 따뜻한 종이색(#fffcf1)에 먹색(#242422) 글자를 씁니다. 노랑(#ffda43)은 제목 아래 획과 검색 버튼에, 옅은 노랑(#ffdf5a)은 선택한 메뉴에 씁니다.
- 폭 1024px 이상에서는 카테고리가 왼쪽에 고정됩니다. 좁은 화면에서는 가로로 밀어 분류를 바꿀 수 있습니다. 자료 카드는 화면 폭에 따라 세 열, 두 열, 한 열로 바뀝니다.
- 사진을 고를 때는 수업 중 하는 일이나 쓰는 도구가 잘 보이는 가로 사진을 우선합니다. 카드에서는 사진 중앙이 보이고 가장자리가 잘릴 수 있습니다. 사진 위에 상태와 책갈피를 표시합니다.
- 상태에는 글자를 함께 표시합니다. ‘준비 중’인 자료는 현재 가능한 링크만 제공합니다. 동작이 가능한 요소는 키보드로 선택할 수 있어야 합니다.
- 새 카테고리와 자료는 materials.js에 추가합니다. 실제 화면에서 쓰는 색상과 반응형 규칙은 playground.css에 있습니다.

<details>
<summary>이전 디자인 기록 · 2026년 12월 17일 사진 적용 전</summary>

아래 내용은 이전 화면을 기록한 자료입니다. 새 화면을 편집할 때는 위 기준을 사용하세요.


colors:
  # ── 강조 (이 시스템의 주인공) ──
  marker: "#ffdc5e"          # 마커 옐로우. 형광펜 자국, 활성 필터, 카드 왼쪽 띠
  marker-soft: "#fff1b8"     # 넓은 면적용 옅은 노랑 (뱃지 배경)
  marker-edge: "#e0a800"     # 1px 선·아이콘 전용. 절대 글자색으로 쓰지 말 것
  marker-dark: "#6e5aa6"     # 다크모드에서 marker가 가리키는 보라

  # ── 액션 ──
  primary: "#1f2a30"         # 먹색. 모든 버튼·주요 액션
  primary-hover: "#0e1619"
  on-primary: "#ffffff"
  link: "#1f2a30"            # 링크도 먹색 + 밑줄. 파랑 링크 없음

  # ── 종이 (카테고리별로 돌아가며 깔린다) ──
  canvas-all: "#f7f7f6"      # 전체
  canvas-game: "#f5faf6"     # 게임 — 민트
  canvas-quiz: "#f3f8ff"     # 퀴즈 — 하늘
  canvas-minecraft: "#fef4f3" # 마인크래프트 — 장미
  canvas-origami: "#fff9f4"  # 종이접기 — 복숭아
  canvas-math: "#fbf7ff"     # 수학영재 — 라일락
  canvas-science: "#f1fafb"  # 과학영재 — 물빛
  surface: "#ffffff"         # 카드·시트
  surface-tint: "#f4f5f5"    # 조용한 카드
  surface-sunk: "#eeefee"    # 입력창 안쪽
  hairline: "#e8eaea"        # 유일한 실제 구분선
  ring: "#00000010"          # 테두리 대신 쓰는 1px inset ring

  # ── 글자 ──
  ink: "#29353c"             # 제목·본문. 순수 검정은 쓰지 않는다
  ink-muted: "#6d767b"       # 메타 줄, 보조 설명
  ink-faint: "#9aa2a6"       # 비활성, '준비 중'
  ink-deepest: "#0b151b"     # 다크모드 배경
  ink-deep: "#15232a"        # 다크모드 카드

  # ── 상태 신호 (각각 한 가지 용도로만) ──
  ready: "#19874d"           # '바로 하기' 점
  caution: "#c2410c"         # '교실 PC 필요' 점
  wip: "#9aa2a6"             # '준비 중' 점

typography:
  # Pretendard Variable 한 벌. 한글이 없는 Graphik/Inter 대신 사용.
  # 한글은 음수 자간을 크게 주면 받침이 뭉개지므로 라틴 기준보다 느슨하게 잡았다.
  display:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "clamp(32px, 4.2vw, 44px)"
    fontWeight: 700
    lineHeight: 1.22
    letterSpacing: "-0.02em"
  heading:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "clamp(24px, 2.6vw, 30px)"
    fontWeight: 700
    lineHeight: 1.32
    letterSpacing: "-0.018em"
  title:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 600
    lineHeight: 1.45
    letterSpacing: "-0.012em"
  body-lg:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.65
    letterSpacing: "-0.006em"
  body:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.62
    letterSpacing: "-0.004em"
  body-strong:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 600
    lineHeight: 1.62
    letterSpacing: "-0.004em"
  button:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.006em"
  label:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: "0"
  meta:
    fontFamily: "Pretendard Variable, Pretendard, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: "0"
  numeral:
    # 숫자·학년 표기 전용. 한글에는 절대 쓰지 말 것 (고정폭에 한글이 없음)
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: "12px"
    fontWeight: 500
    letterSpacing: "0"

rounded:
  none: "0px"      # 형광펜 자국 — 둥글리면 마커가 아니라 '칩'이 된다
  xs: "3px"        # 뱃지
  sm: "6px"        # 버튼, 입력창
  md: "8px"        # 태그 칩
  lg: "12px"       # 카드
  full: "9999px"   # 카테고리 알약, 상태 점

spacing:
  xs: "6px"
  sm: "10px"
  md: "16px"
  lg: "24px"
  xl: "40px"
  xxl: "64px"      # 페이지 좌우 여백 기준값
  section: "96px"

elevation:
  flat: "none"                                              # 종이 바탕
  card: "inset 0 0 0 1px {colors.ring}, 0 1px 2px #0000000a, 0 4px 10px -4px #0000000d"
  card-hover: "inset 0 0 0 1px #00000018, 0 2px 4px #0000000f, 0 10px 22px -8px #00000014"
  float: "0 4px 12px #00000014, 0 16px 32px -12px #0000001f"

components:
  page:
    backgroundColor: "{colors.canvas-all}"   # 카테고리 선택에 따라 교체
    textColor: "{colors.ink}"
    maxWidth: "840px"
    padding: "{spacing.xxl}"

  site-title:
    typography: "{typography.display}"
    textColor: "{colors.ink}"
    # 제목 일부에 highlight-mark를 깐다 (예: 수업"놀이터")

  highlight-mark:
    backgroundColor: "{colors.marker}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    padding: "0 2px"
    # 이 시스템을 정의하는 컴포넌트. 각진 사각형, 글자 굵기는 한 단계 올린다

  search-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    placeholderColor: "{colors.ink-faint}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.sm}"
    padding: "12px 16px"
    height: "48px"
    boxShadow: "{elevation.card}"
    focusRing: "0 0 0 3px {colors.marker}"   # 포커스는 노랑으로

  category-pill:
    backgroundColor: "transparent"
    textColor: "{colors.ink-muted}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "8px 16px"
    height: "38px"
  category-pill-active:
    backgroundColor: "{colors.marker}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "8px 16px"
    height: "38px"

  tag-chip:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.meta}"
    rounded: "{rounded.md}"
    padding: "4px 10px"
    boxShadow: "inset 0 0 0 1px {colors.ring}"
  tag-chip-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.meta}"
    rounded: "{rounded.md}"
    padding: "4px 10px"

  material-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
    boxShadow: "{elevation.card}"
    hoverShadow: "{elevation.card-hover}"
    # hover 시 왼쪽에 4px marker 띠가 들어온다. 이동(transform)은 주지 않는다

  card-title:
    typography: "{typography.title}"
    textColor: "{colors.ink}"
  card-desc:
    typography: "{typography.body}"
    textColor: "{colors.ink-muted}"
  card-meta:
    typography: "{typography.meta}"
    textColor: "{colors.ink-faint}"

  badge-ready:
    backgroundColor: "{colors.marker}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: "2px 7px"
    dotColor: "{colors.ready}"
  badge-caution:
    backgroundColor: "{colors.marker-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: "2px 7px"
    dotColor: "{colors.caution}"
  badge-wip:
    backgroundColor: "{colors.surface-tint}"
    textColor: "{colors.ink-faint}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: "2px 7px"
    dotColor: "{colors.wip}"

  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "11px 18px"
    height: "44px"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "11px 18px"
    height: "44px"
    boxShadow: "inset 0 0 0 1px {colors.ring}"

  collection-card:
    # ZEP퀴즈처럼 수십 개가 묶이는 자료용. 카드 뒤에 시트 두 장을 겹쳐 '묶음'임을 보인다
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
    boxShadow: "{elevation.card}"
    stackOffset: "4px"

  disclosure-row:
    backgroundColor: "transparent"
    textColor: "{colors.ink-muted}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    borderTop: "1px solid {colors.hairline}"
    # '교실에서 실행하는 방법' 같은 접힘 영역

  empty-state:
    backgroundColor: "transparent"
    textColor: "{colors.ink-faint}"
    typography: "{typography.body-lg}"

  footer:
    backgroundColor: "transparent"
    textColor: "{colors.ink-muted}"
    typography: "{typography.meta}"
    padding: "{spacing.xxl}"
    borderTop: "1px solid {colors.hairline}"
---

## 개요

이 사이트는 마케팅 페이지가 아니라 **자료를 찾으러 오는 목록**이다. 그래서 그라데이션도, 히어로 이미지도, 떠다니는 목업도 없다. 옅은 색지 한 장, 그 위에 뜬 흰 카드들, 그리고 중요한 말 밑에 그어진 노란 형광펜 한 줄이 전부다.

색을 쓰는 규칙은 하나다. **액션은 먹색, 강조는 노랑.** 버튼과 링크는 전부 `{colors.primary}` 먹색이고, `{colors.marker}` 노랑은 버튼에 절대 들어가지 않는다. 노랑이 버튼으로 내려가는 순간 페이지에서 가장 흔한 색이 되어 강조 기능을 잃고, 흰 글자와의 대비도 1.6:1로 무너진다. 노랑은 제목의 형광펜, 선택된 카테고리 알약, 검색창 포커스 링, '바로 하기' 뱃지, 카드 hover 띠 — 이 다섯 군데에만 쓴다.

**핵심 특징**
- 카테고리마다 페이지 바탕색이 바뀐다. 종이 색은 모두 명도 0.97 이상이라 '브랜드 색'이 아니라 '종이 재질'로 읽힌다. 컴포넌트는 어떤 바탕이 깔려 있든 그대로 쓴다.
- 테두리를 거의 쓰지 않는다. 카드의 가장자리는 `border`가 아니라 그림자 안쪽의 1px inset ring이다. 실제 `border`를 쓰는 곳은 `{disclosure-row}`와 `{footer}`의 구분선뿐이다.
- 강조는 색이 아니라 굵기로 먼저 만든다. 같은 크기에서 400 → 600으로 올리는 것이 1순위고, 그래도 부족할 때 형광펜을 긋는다.
- 다크모드에서 노랑은 보라 `{colors.marker-dark}`로 교체된다. 어두운 바탕 위의 노랑은 눈을 찌른다.

## 정보 구조

### 대분류 (카드의 소속은 반드시 1개)

| 카테고리 | 바탕색 | 들어가는 것 |
|---|---|---|
| 게임 | `{colors.canvas-game}` | 부루마블 세계여행, 딕싯, 텔레스트레이션, 무역놀이 |
| 퀴즈 | `{colors.canvas-quiz}` | ZEP퀴즈 (교과서 단원별 묶음) |
| 마인크래프트 | `{colors.canvas-minecraft}` | 마인크래프트 맵, 코드, 수업자료 |
| 종이접기 | `{colors.canvas-origami}` | 종이접기, 노작활동 |
| 수학영재 | `{colors.canvas-math}` | 수학 심화·영재 활동 |
| 과학영재 | `{colors.canvas-science}` | 과학 심화·영재 활동 |

2026-12-17에 위 여섯 개로 바꿨다. 카테고리는 앞으로 계속 늘어나며, `materials.js`의 `CATEGORIES`에 한 줄을 추가하면 된다.

### 태그 (중복 허용, 필터용)

- **교과** — 수학 · 과학 · 사회 · 국어 · 창체·실과
- **대상** — 1~2학년 · 3~4학년 · 5~6학년 · 심화·영재 · 교사
- **준비물** — 바로 하기 · 교실 PC · 태블릿 · 인쇄물
- **시간** — 10분 · 1차시 · 2차시 이상
- **주제** — AI·디지털 · 세계와 문화 · 수학 이야기 · 발명·메이커 · 환경

수학영재·과학영재는 카테고리로 둔다. 일반 학급에서도 쓰는 자료라면 '심화·영재'와 해당 학년 태그를 함께 달아 필터에서도 보이게 한다.

### 묶음 자료

ZEP퀴즈처럼 수십 개가 쌓이는 자료는 목록에 낱개로 풀지 않는다. 메인에는 `{collection-card}` 하나만 두고 — 뒤에 시트 두 장을 4px씩 어긋나게 겹쳐 묶음임을 보인다 — 교과서 단원 기준 하위 페이지로 들어가게 한다. 카드에는 개수를 적는다(예: `5-2 수학 · 24개`).

## 타이포그래피

Pretendard Variable 한 벌로 끝낸다. 세리프는 쓰지 않는다. 고정폭(JetBrains Mono)은 숫자와 학년 표기 같은 라틴·숫자 전용이고, **한글에는 절대 쓰지 않는다** — 고정폭 글꼴에 한글이 없어서 시스템 글꼴로 떨어지면서 줄이 들쭉날쭉해진다.

자간은 원본 분석보다 느슨하게 잡았다. Graphik 기준의 -0.019em을 한글에 그대로 쓰면 받침이 앞 글자에 붙는다. 제목은 -0.02em까지 조이되 본문은 -0.004em에 두고, 13px 이하는 0으로 푼다.

줄 간격은 반대로 넉넉하다. 한글은 글자틀이 꽉 차 있어서 라틴과 같은 1.5로는 답답하다. 본문은 1.62를 기준으로 한다.

크기 단계는 적게 유지한다. `{typography.title}` 18px 다음이 바로 `{typography.heading}` 24px 이상이고 그 사이는 비워 둔다. 중간 단계를 만들면 목록의 리듬이 흐려진다.

## 레이아웃

본문 열은 최대 840px, 좌우 여백은 `{spacing.xxl}`. 카드는 **1열 세로 나열**을 기본으로 한다. 자료 하나하나에 설명·뱃지·태그·버튼이 붙기 때문에 2열로 깔면 카드 안이 좁아져 줄바꿈이 지저분해진다. 자료가 30개를 넘어가면 그때 1024px 이상에서만 2열로 전환한다.

검색창은 항상 카테고리 알약 **위**에 둔다. 교사는 보통 '딕싯'처럼 이름을 알고 들어오지, 분류를 훑어 내려오지 않는다.

카테고리가 5개를 넘으므로 1024px 이상에서는 왼쪽 세로 메뉴로 둔다. 그보다 좁으면 가로 한 줄로 두고 넘치면 옆으로 민다.

### 반응형

| 폭 | 변화 |
|---|---|
| ~480px | 좌우 여백 `{spacing.md}`, 카테고리 알약 가로 스크롤, 태그 칩 줄 접기 |
| 480~768px | 좌우 여백 `{spacing.lg}`, 카드 1열 유지 |
| 768px~ | 좌우 여백 `{spacing.xxl}`, 본문 최대 840px |
| 1024px~ | 왼쪽 세로 메뉴, 전체 최대 1000px |

터치 대상은 모두 44px 이상. 교실 태블릿에서 열리는 사이트이므로 `{button-primary}`의 44px 높이는 줄이지 않는다.

## 카드 규칙

한 카드는 위에서부터 이 순서다.

1. 제목 + 상태 뱃지 (같은 줄)
2. 한 줄 설명 — `{colors.ink-muted}`
3. 태그 칩 — 최대 3개까지만. 넘으면 교과·대상·준비물 순으로 자른다
4. 액션 버튼 — 먹색 1개. 보조 액션이 있으면 `{button-secondary}`로 옆에
5. (선택) 접힘 행 — '교실에서 실행하는 방법' 같은 것

상태 뱃지는 세 가지뿐이고, 각각 앞에 색 점을 하나 찍는다. 색만으로 구분하면 색각 이상인 사람에게는 같은 뱃지로 보이기 때문에, 글자가 항상 상태를 말한다.

- **바로 하기** — `{badge-ready}`, 초록 점. 링크만 열면 끝나는 자료
- **교실 PC 필요** — `{badge-caution}`, 주황 점. 설치·실행이 필요한 자료
- **준비 중** — `{badge-wip}`, 회색 점. 카드 전체 투명도 0.7

hover 시에는 카드를 띄우거나 움직이지 않는다. 그림자를 `{elevation.card-hover}`로 한 단계 올리고 왼쪽에 4px `{colors.marker}` 띠를 넣는 것으로 끝낸다. 목록이 길어서 카드가 들썩이면 눈이 피로하다.

## 다크모드

바탕은 `{colors.ink-deepest}`, 카드는 `{colors.ink-deep}`, 글자는 `#e1e5e8`. 종이 색은 다크모드에서 전부 꺼지고 바탕 하나로 통일된다 — 어두운 바탕에서 0.97 명도의 차이는 어차피 보이지 않는다. 카테고리 구분은 알약의 활성 색만으로 한다.

`{colors.marker}`는 `{colors.marker-dark}` 보라로 교체한다. 형광펜 위의 글자는 흰색으로 뒤집는다.

## Do

- 노랑은 형광펜·활성 알약·포커스 링·'바로 하기' 뱃지·카드 hover 띠, 이 다섯 군데에만 쓴다.
- 모든 버튼과 링크는 먹색으로 한다. 링크에는 항상 밑줄을 긋는다 — 색만으로 링크를 표시하지 않는다.
- 카테고리를 바꾸면 페이지 바탕색도 함께 바꾼다. 이 전환이 이 사이트의 가장 큰 재미다.
- 가장자리가 필요하면 `border` 대신 그림자 안쪽 inset ring을 쓴다.
- 강조는 굵기(400→600)로 먼저 해결하고, 그래도 모자랄 때 형광펜을 긋는다.
- 상태는 색 점과 글자를 함께 쓴다.
- 카드 제목은 자료 이름 그대로 쓴다. '재미있는 세계여행 게임!' 같은 홍보 문구로 바꾸지 않는다.

## Don't

- 노랑 버튼을 만들지 않는다. 대비가 무너진다.
- 형광펜을 둥글리지 않는다. radius가 들어가는 순간 손으로 그은 자국이 아니라 칩이 된다.
- 두 번째 강조색을 들이지 않는다. 초록·주황·회색은 상태 점 전용이고 팔레트가 아니다.
- 한글에 고정폭 글꼴을 쓰지 않는다.
- 글자색으로 `{colors.marker-edge}`를 쓰지 않는다. 흰 바탕에서 2.4:1이라 읽히지 않는다 — 1px 선과 아이콘에만 쓴다.
- 폰트 크기에 breakpoint를 만들지 않는다. `clamp()`의 하한을 조정한다.
- 컴포넌트 안에 바탕색을 박아 넣지 않는다. 바탕은 페이지가 쥐고 있다.
- hover에 `transform`을 주지 않는다.

</details>
