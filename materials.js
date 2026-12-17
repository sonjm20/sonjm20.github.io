// 자료 목록입니다. 자료를 추가하려면 { ... }, 한 덩어리를 복사해 내용을 바꾸세요.
// 이 파일은 누구나 볼 수 있습니다. 학생 이름이나 비공개 링크를 적지 마세요.
//
// cat     아래 CATEGORIES의 id 중 하나
// status  play(바로 하기) | pc(교실 PC 필요) | soon(준비 중)
// chips   카드에 보이는 태그. 3개까지
// filters 필터와 검색에 쓰는 태그
//   교과   수학, 과학, 사회, 국어, 창체·실과
//   대상   1~2학년, 3~4학년, 5~6학년, 심화·영재, 교사
//   준비물 바로 하기, 교실 PC, 태블릿, 인쇄물
//   시간   10분, 1차시, 2차시 이상
//   주제   AI·디지털, 세계와 문화, 수학 이야기, 발명·메이커, 환경
// links   [버튼 글자, 주소]. 첫 번째가 주 버튼
// stack   여러 자료를 묶은 카드면 true

// 카테고리입니다. 한 줄을 추가하면 메뉴에 나타납니다. bg는 골랐을 때의 바탕색(아주 옅은 색)입니다.
window.CATEGORIES = [
  { id: "game",      name: "게임",         bg: "#f5faf6" },
  { id: "quiz",      name: "퀴즈",         bg: "#f3f8ff" },
  { id: "minecraft", name: "마인크래프트", bg: "#fef4f3" },
  { id: "origami",   name: "종이접기",     bg: "#fff9f4" },
  { id: "math",      name: "수학영재",     bg: "#fbf7ff" },
  { id: "science",   name: "과학영재",     bg: "#f1fafb" }
];

window.MATERIALS = [
  {
    cat: "game",
    title: "부루마블 세계여행",
    desc: "세계 여러 나라를 여행하는 보드게임. 교실 TV에 띄워 함께 합니다.",
    status: "play",
    chips: ["사회", "1~2학년", "세계와 문화"],
    filters: { 교과: ["사회"], 대상: ["1~2학년"], 준비물: ["바로 하기"], 주제: ["세계와 문화"] },
    links: [["게임 열기", "https://sonjm20.github.io/kids-world-tour/"]]
  },
  {
    cat: "game",
    title: "텔레스트레이션 온라인",
    desc: "단어를 그림으로, 그림을 다시 단어로 전달하는 게임. 처음 열 때 1분쯤 걸릴 수 있습니다.",
    status: "play",
    chips: ["3~8명", "그림", "1차시"],
    filters: { 교과: ["국어"], 대상: ["3~4학년"], 준비물: ["바로 하기", "태블릿"], 시간: ["1차시"] },
    links: [["게임 열기", "https://telestrations-no57.onrender.com/"]]
  },
  {
    cat: "game",
    title: "딕싯 온라인",
    desc: "그림 카드에 어울리는 제시어를 만들고 맞히는 게임. 처음 열 때 1분쯤 걸릴 수 있습니다.",
    status: "play",
    chips: ["3~6명", "이야기", "1차시"],
    filters: { 교과: ["국어"], 대상: ["3~4학년"], 준비물: ["바로 하기", "태블릿"], 시간: ["1차시"] },
    links: [["게임 열기", "https://dixitgame.onrender.com/"]]
  },
  {
    cat: "game",
    title: "무역놀이 온라인",
    desc: "여럿이 함께하는 실시간 무역 학습 게임",
    status: "soon",
    chips: ["사회", "5~6학년", "2차시 이상"],
    filters: { 교과: ["사회"], 대상: ["5~6학년"], 시간: ["2차시 이상"], 주제: ["세계와 문화"] },
    links: [["GitHub에서 보기", "https://github.com/sonjm20/Trading-simulation-game"]]
  },
  {
    cat: "origami",
    title: "둘리와보거스TV",
    desc: "손으로 만들기와 보드게임 등 스마트폰 없이 노는 방법을 소개하는 유튜브 채널",
    status: "play",
    chips: ["종이접기", "만들기", "보드게임"],
    filters: { 교과: ["창체·실과"], 준비물: ["바로 하기"] },
    links: [["유튜브 열기", "https://www.youtube.com/@tv-1946"]]
  }
];
