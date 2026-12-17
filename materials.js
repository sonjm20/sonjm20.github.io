// 자료 목록입니다. 자료를 추가하려면 { ... }, 한 덩어리를 복사해 내용을 바꾸세요.
// status: "play"(바로 하기) | "pc"(교실 PC 필요) | "soon"(준비 중)
// 이 파일은 누구나 볼 수 있습니다. 학생 이름이나 비공개 링크를 적지 마세요.
window.MATERIALS = [
  {
    title: "부루마블 세계여행",
    desc: "세계 여러 나라를 여행하는 보드게임",
    tags: ["사회", "세계 여러 나라"],
    status: "play",
    url: "https://sonjm20.github.io/kids-world-tour/"
  },
  {
    title: "텔레스트레이션 온라인",
    desc: "단어를 그림으로, 그림을 다시 단어로 전달하는 게임",
    tags: ["3~8명", "그림"],
    status: "pc",
    url: "https://github.com/sonjm20/telestrations",
    run: ["npm install", "npm start"]
  },
  {
    title: "딕싯 온라인",
    desc: "그림 카드에 어울리는 제시어를 만들고 맞히는 게임. 처음 열 때 1분쯤 걸릴 수 있습니다.",
    tags: ["3~6명", "이야기"],
    status: "play",
    url: "https://dixitgame.onrender.com/"
  },
  {
    title: "무역놀이 온라인",
    desc: "여럿이 함께하는 실시간 무역 학습 게임",
    tags: ["사회", "5~6학년"],
    status: "soon",
    url: "https://github.com/sonjm20/Trading-simulation-game"
  }
];
