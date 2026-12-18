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
// page    설명 페이지가 있는 자료는 같은 탭에서 이 경로로 이동합니다.
// help    (선택) '사용 방법'에 접어 둘 순서. more는 그 아래에 붙는 추가 링크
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
    cat: "minecraft",
    title: "좌표 건축실",
    desc: "점, 선, 평면, 입체를 블록으로 쌓으며 X·Y·Z 좌표를 배우는 프로그램. 마인크래프트 없이 열립니다.",
    status: "play",
    chips: ["수학", "좌표", "코딩"],
    filters: { 교과: ["수학"], 준비물: ["바로 하기"], 주제: ["AI·디지털"] },
    links: [["좌표 건축실 열기", "minecraft/coordinate-lab/"], ["교사용 안내", "minecraft/coordinate-lab/guide.txt"]]
  },
  {
    cat: "minecraft",
    title: "인천원당초등학교",
    page: "minecraft/wondang-school/",
    image: "minecraft/wondang-school/wondang_school_v2_preview.png",
    desc: "정문 오르막과 계단식 화단을 지나 본관과 운동장을 둘러보는 학교 건축 맵입니다.",
    status: "pc",
    chips: ["우리 학교", "건축", "코딩"],
    filters: { 교과: ["사회", "창체·실과"], 준비물: ["교실 PC"], 주제: ["AI·디지털"] },
    links: [
      ["건축 코드", "minecraft/wondang-school/wondang_school_v2.txt"],
      ["MakeCode Python 원본", "minecraft/wondang-school/wondang_school_v2.py"],
      ["전체 미리보기", "minecraft/wondang-school/wondang_school_v2_preview.png"],
      ["오르막과 화단", "minecraft/wondang-school/wondang_school_v2_slope.png"],
      ["학교 배치도", "minecraft/wondang-school/wondang_school_v2_plan.png"]
    ]
  },
  {
    cat: "minecraft",
    title: "시간의 협곡 탐사대",
    page: "minecraft/canyon/",
    image: "minecraft/canyon/camp.webp",
    desc: "퇴적층, 화석, 습곡, 단층, 협곡까지 여덟 곳을 탐사하는 월드. 학생 기록지와 40분 수업안이 있습니다.",
    status: "pc",
    chips: ["과학", "지층과 지형", "1차시"],
    filters: { 교과: ["과학"], 준비물: ["교실 PC", "인쇄물"], 시간: ["1차시"] },
    links: [["월드 받기", "minecraft/canyon/Canyon_Expedition.mcworld"], ["기록지·수업안 PDF", "minecraft/canyon/Canyon_Fieldbook.pdf"], ["탐사 지도", "minecraft/canyon/Canyon_Atlas.jpg"]],
    help: ["월드 파일을 받습니다.", "Minecraft Education에서 플레이 → 가져오기를 누르고 받은 파일을 고릅니다.", "1번 캠프에서 해설사를 마우스 오른쪽 버튼으로 누르면 탐사가 시작됩니다."]
  },
  {
    cat: "minecraft",
    title: "신비한 대칭나라",
    page: "minecraft/symmetry-kingdom/",
    image: "minecraft/symmetry-kingdom/plaza.webp",
    desc: "두 궁전과 도형 광장을 돌며 안내자 여덟 명의 대칭 퀴즈를 푸는 맵",
    status: "pc",
    chips: ["수학", "대칭", "퀴즈"],
    filters: { 교과: ["수학"], 준비물: ["교실 PC"], 주제: ["수학 이야기"] },
    links: [["건축 코드", "minecraft/symmetry-kingdom/symmetry_kingdom.txt"], ["사용 안내·정답", "minecraft/symmetry-kingdom/guide.txt"], ["미리보기", "minecraft/symmetry-kingdom/preview.png"]],
    help: ["새 크리에이티브 평지 월드를 만들고 지면에 섭니다. 기존 건물이 지워질 수 있으니 꼭 새 월드에서 하세요.", "C 키를 누르고 MakeCode → 새 프로젝트 → Python을 고릅니다.", "코드 전체를 복사해 붙여 넣고 실행(▶)합니다.", "게임 채팅에 kingdom을 입력합니다. 앞에 /는 붙이지 않습니다."]
  },
  {
    cat: "minecraft",
    title: "대칭 탐험 3종",
    page: "minecraft/symmetry-trio/",
    desc: "선대칭, 점대칭, 회전대칭 무늬의 빈 곳을 채우는 맵 세 가지",
    status: "pc",
    chips: ["수학", "5~6학년", "1차시"],
    filters: { 교과: ["수학"], 대상: ["5~6학년"], 준비물: ["교실 PC"], 시간: ["1차시"], 주제: ["수학 이야기"] },
    links: [["선대칭 코드", "minecraft/symmetry-trio/1_mirror.txt"], ["점대칭 코드", "minecraft/symmetry-trio/2_halfturn.txt"], ["회전대칭 코드", "minecraft/symmetry-trio/3_rotation.txt"], ["수업 활동 안내", "minecraft/symmetry-trio/lesson.txt"], ["미리보기", "minecraft/symmetry-trio/preview.png"]],
    help: ["새 크리에이티브 평지 월드를 만들고 지면에 섭니다. 기존 건물이 지워질 수 있으니 꼭 새 월드에서 하세요.", "C 키를 누르고 MakeCode → 새 프로젝트 → Python을 고릅니다.", "코드 전체를 복사해 붙여 넣고 실행(▶)합니다.", "게임 채팅에 build를 입력합니다. 앞에 /는 붙이지 않습니다."],
    more: [["선대칭 과제 그림", "minecraft/symmetry-trio/1_mirror_task.png"], ["점대칭 과제 그림", "minecraft/symmetry-trio/2_halfturn_task.png"], ["회전대칭 과제 그림", "minecraft/symmetry-trio/3_rotation_task.png"], ["전체 사용설명서", "minecraft/symmetry-trio/guide.txt"]]
  },
  {
    cat: "minecraft",
    title: "평면 대칭 작품",
    page: "minecraft/symmetry-art/",
    image: "minecraft/symmetry-art/butterfly.webp",
    desc: "나비, 꽃병, 집, 물고기, 바람개비, 꽃을 바닥에 그리는 코드와 도안",
    status: "pc",
    chips: ["수학", "대칭", "도안"],
    filters: { 교과: ["수학"], 준비물: ["교실 PC", "인쇄물"], 주제: ["수학 이야기"] },
    links: [["건축 코드", "minecraft/symmetry-art/symmetry_six_small.txt"], ["도안 묶음 받기", "minecraft/symmetry-art/symmetry_art_2d.zip"], ["미리보기", "minecraft/symmetry-art/preview.png"]],
    help: ["새 크리에이티브 평지 월드를 만들고 지면에 섭니다. 기존 건물이 지워질 수 있으니 꼭 새 월드에서 하세요.", "C 키를 누르고 MakeCode → 새 프로젝트 → Python을 고릅니다.", "코드 전체를 복사해 붙여 넣고 실행(▶)합니다.", "게임 채팅에 draw를 입력합니다. 앞에 /는 붙이지 않습니다."]
  },
  {
    cat: "minecraft",
    title: "경복궁",
    page: "minecraft/gyeongbokgung/",
    image: "minecraft/gyeongbokgung/palace.webp",
    desc: "광화문부터 근정전, 경회루까지 자동으로 짓는 코드",
    status: "pc",
    chips: ["사회", "역사", "건축"],
    filters: { 교과: ["사회"], 준비물: ["교실 PC"] },
    links: [["건축 코드", "minecraft/gyeongbokgung/gyeongbokgung.txt"]],
    help: ["새 크리에이티브 평지 월드를 만듭니다. 기존 건물이 지워질 수 있으니 꼭 새 월드에서 하세요.", "C 키를 누르고 MakeCode → 새 프로젝트 → Python을 고릅니다.", "코드 전체를 붙여 넣고, 첫 부분의 ox, oy, oz를 건축할 위치에 맞춘 뒤 실행(▶)합니다.", "게임 채팅에 all을 입력합니다. 앞에 /는 붙이지 않습니다."]
  },
  {
    cat: "minecraft",
    title: "하나되는 세계",
    page: "minecraft/one-world/",
    desc: "한국과 콜롬비아 국기를 담은 광장 둘레에 네 모둠이 건물을 짓는 맵",
    status: "pc",
    chips: ["사회", "국제교류", "모둠 활동"],
    filters: { 교과: ["사회"], 준비물: ["교실 PC"], 주제: ["세계와 문화"] },
    links: [["바람개비형 코드", "minecraft/one-world/wonder_map_1.txt"], ["중앙 광장형 코드", "minecraft/one-world/wonder_map_2.txt"], ["사용 안내", "minecraft/one-world/guide.txt"], ["미리보기", "minecraft/one-world/preview.png"]],
    help: ["새 크리에이티브 평지 월드를 만들고 지면에 섭니다. 기존 건물이 지워질 수 있으니 꼭 새 월드에서 하세요.", "C 키를 누르고 MakeCode → 새 프로젝트 → Python을 고릅니다.", "코드 전체를 복사해 붙여 넣고 실행(▶)합니다.", "게임 채팅에 build를 입력합니다. 앞에 /는 붙이지 않습니다."]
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
