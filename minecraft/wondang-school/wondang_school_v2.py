# ============================================================
# 인천원당초등학교 VERSION 2 — 전체 2배 / 넓은 통로 / 오르막·화단
# Minecraft Education > 코드 빌더(C) > MakeCode > Python
#
# V1은 별도 보관했습니다. 이 파일은 V2 전체 코드입니다.
# 새 평지 월드의 지면에 서서 실행(▶) 후 채팅에 school 입력.
# 기존 건물이나 지형이 없는 넓은 장소를 사용하세요.
#
# [V2 변경]
# - 기존 건물/운동장/조형물의 가로·세로·높이 2배. 운동장 80 x 134.
# - 본관과 운동장 사이에 폭 20블록 추가. 긴 회색 통로 약 30블록 폭.
# - 정문부터 약 114블록 길이의 오르막: 바닥 Y +5 -> +15.
# - 모든 건물 1층 바닥과 오르막 끝, 본관 앞 넓은 통로는 Y +15.
# - 올라가는 방향 왼쪽 10단 화단과 건물 벽 쪽 화단, 풀과 꽃.
# - 2배 확대로 생기는 2블록 높이 계단은 1블록씩 오르게 세분화.
#
# [방위]
# 대화의 설명 명칭: 정문=남쪽, 주차장/후문=동쪽.
# 이 명칭은 설명용이며 실제 게임 좌표 방향은 V1과 같습니다.
# 처음 지정한 기준점에서 +X와 -Z 방향으로 건축합니다.
#
# [명령어: 슬래시 없이 입력]
# school: 전체 / site: 부지 초기화 / buildings: 건물 / field: 운동장
# details: 조경·출입문·통로 / ramp: 오르막과 계단식 화단
# front: 정문 / back: 후문 / view: 전체 공중뷰 / slope: 경사로 위
# here: 새 기준점 지정(지면에서) / stop: 중단 / help: 명령어
#
# 작업 영역: 기준점 X -12..255, Z -245..12, Y +2..+95.
# school/site는 이 범위의 기존 건축물을 지웁니다.
# 원본 V1 월드를 보존하려면 새 월드 또는 충분히 떨어진 장소에서 실행.
# 건축 도중 플레이어가 구역 로딩을 위해 자동 이동합니다.
# 사진에 없는 치수/고저차/내부는 추정 모형입니다.
# ============================================================

SCALE = 2
EXTRA_GAP = 10   # 설계 좌표 10칸 = 실제 20블록 추가
FIRST_FLOOR_TOP = 15
RAMP_LOW = 5
RAMP_HIGH_X = 112
RAMP_LOW_X = 226
FURNITURE = True
LOAD_DELAY = 500

ox = 0
oy = 0
oz = 0
origin_ready = False
busy = False
cancelled = False
failure_count = 0
camera_x = 10000
camera_n = 10000
zone_x = 0
zone_y = 0


def point(x, y, north):
    # 실제 블록 단위. 모형의 방위 표기와 게임 좌표는 구분합니다.
    return world(ox + x, oy + y, oz - north)


def use_zone(x_offset, y_offset):
    global zone_x, zone_y
    zone_x = x_offset
    zone_y = y_offset


def set_origin():
    global ox, oy, oz, origin_ready, camera_x, camera_n
    p = player.position()
    ox = Math.floor(p.get_value(Axis.X))
    oy = Math.floor(p.get_value(Axis.Y)) - 1
    oz = Math.floor(p.get_value(Axis.Z))
    if oy < -64 or oy > 180:
        origin_ready = False
        player.say("지면 높이를 확인하세요. 평지에 서서 here를 입력하세요.")
        return
    origin_ready = True
    camera_x = 10000
    camera_n = 10000
    player.say("V2 기준점: " + str(ox) + ", " + str(oy) + ", " + str(oz))


def near_area(x, north):
    global camera_x, camera_n
    if abs(camera_x - x) > 30 or abs(camera_n - north) > 30:
        player.teleport(point(x, 100, north))
        camera_x = x
        camera_n = north
        loops.pause(LOAD_DELAY)


def fill_already_matches(material, x1, y1, n1, x2, y2, n2):
    cx = Math.floor((x1 + x2) / 2)
    cy = Math.floor((y1 + y2) / 2)
    cn = Math.floor((n1 + n2) / 2)
    return blocks.test_for_block(material, point(x1, y1, n1)) and blocks.test_for_block(material, point(x2, y2, n2)) and blocks.test_for_block(material, point(cx, cy, cn))


def raw_put(material, x1, y1, n1, x2, y2, n2):
    # 실제 좌표를 먼저 계산하고 나눠 채워 확대 후에도 한도가 지켜집니다.
    global cancelled, failure_count, camera_x, camera_n
    if cancelled:
        return
    xa = min(x1, x2)
    xb = max(x1, x2)
    ya = min(y1, y2)
    yb = max(y1, y2)
    na = min(n1, n2)
    nb = max(n1, n2)
    for xx in range(xa, xb + 1, 32):
        for nn in range(na, nb + 1, 32):
            if cancelled:
                return
            xe = min(xx + 31, xb)
            ne = min(nn + 31, nb)
            cx = Math.floor((xx + xe) / 2)
            cn = Math.floor((nn + ne) / 2)
            near_area(cx, cn)
            for yy in range(ya, yb + 1, 16):
                if cancelled:
                    return
                ye = min(yy + 15, yb)
                ok = blocks.fill(material, point(xx, yy, nn), point(xe, ye, ne), FillOperation.REPLACE)
                if cancelled:
                    return
                if not ok:
                    ok = fill_already_matches(material, xx, yy, nn, xe, ye, ne)
                if not ok:
                    player.teleport(point(cx, 100, cn))
                    camera_x = cx
                    camera_n = cn
                    loops.pause(1200)
                    if cancelled:
                        return
                    ok = blocks.fill(material, point(xx, yy, nn), point(xe, ye, ne), FillOperation.REPLACE)
                    if not ok:
                        ok = fill_already_matches(material, xx, yy, nn, xe, ye, ne)
                    if not ok:
                        failure_count += 1
                        cancelled = True
                        player.say("배치 실패: 권한/월드 높이/구역 로딩을 확인하세요.")
                        player.say("위치: " + str(ox + xx) + ", " + str(oy + yy) + ", " + str(oz - nn))
                        return


def put(material, x1, y1, n1, x2, y2, n2):
    # 원래 블록 하나를 2x2x2로 치환: 끝점도 +1 처리해 빈틈이 없습니다.
    xa = (min(x1, x2) + zone_x) * SCALE
    xb = (max(x1, x2) + zone_x + 1) * SCALE - 1
    ya = min(y1, y2) * SCALE + zone_y
    yb = (max(y1, y2) + 1) * SCALE - 1 + zone_y
    na = min(n1, n2) * SCALE
    nb = (max(n1, n2) + 1) * SCALE - 1
    raw_put(material, xa, ya, na, xb, yb, nb)


def dot(material, x, y, north):
    put(material, x, y, north, x, y, north)


def ring(material, x1, y, n1, x2, n2):
    put(material, x1, y, n1, x2, y, n1)
    put(material, x1, y, n2, x2, y, n2)
    put(material, x1, y, n1, x1, y, n2)
    put(material, x2, y, n1, x2, y, n2)


def street_height(north):
    return max(1, 15 - Math.floor(max(0, north - 6) / 3))


def prepare_site():
    player.say("1/5 V2 부지 정리: 268 x 258블록")
    raw_put(AIR, -12, 2, -12, 255, 95, 245)
    raw_put(GRASS, -12, 0, -12, 255, 1, 245)
    # 낮은 운동장 부지
    raw_put(DIRT, 6, 2, 12, 229, 4, 233)
    raw_put(GRASS, 6, 5, 12, 229, 5, 233)
    # 모든 교사동의 기반은 같은 높이. 외부 광장도 1층 바닥과 평평하게 연결.
    raw_put(DIRT, 6, 6, 12, 137, 14, 233)
    raw_put(GRASS, 6, FIRST_FLOOR_TOP, 12, 137, FIRST_FLOOR_TOP, 233)
    raw_put(DIRT, 138, 6, 186, 229, 14, 233)
    raw_put(GRASS, 138, FIRST_FLOOR_TOP, 186, 229, FIRST_FLOOR_TOP, 233)
    # 높은 교사동 기초와 운동장 가장자리의 옹벽
    raw_put(STONE_BRICKS, 136, 6, 12, 137, 14, 167)
    raw_put(BRICKS, 138, 6, 186, 225, 13, 187)
    raw_put(STONE_BRICKS, 6, 2, 12, 6, 14, 233)
    raw_put(STONE_BRICKS, 228, 2, 12, 229, 4, 233)
    # 주차장 쪽 외부 도로는 높은 부지 높이에 접속합니다.
    raw_put(DIRT, -12, 2, -10, 255, 14, 5)
    raw_put(GRAY_CONCRETE, -12, 15, -10, 255, 15, 5)
    raw_put(RED_TERRACOTTA, -10, 15, 6, 235, 15, 11)
    for xx in range(-8, 250, 20):
        raw_put(YELLOW_CONCRETE, xx, 15, -4, xx + 8, 15, -3)
    # 정문 도로와 후문 도로의 고저차도 1블록씩 연결합니다.
    for north in range(6, 246):
        h = street_height(north)
        if h > 1:
            raw_put(DIRT, 230, 2, north, 255, h, north)
        raw_put(RED_TERRACOTTA, 230, h, north, 235, h, north)
        raw_put(GRAY_CONCRETE, 236, h, north, 255, h, north)
        if Math.floor(north / 10) % 2 == 0:
            raw_put(YELLOW_CONCRETE, 246, h, north, 247, h, north)
    for north in range(172, 188, 4):
        raw_put(WHITE_CONCRETE, 236, 1, north, 255, 1, north + 1)
    # 상부 광장, 주차장, 넓어진 회색 보행 통로
    raw_put(LIGHT_GRAY_CONCRETE, 8, 15, 60, 137, 15, 193)
    raw_put(GRAY_CONCRETE, 12, 15, 16, 103, 15, 59)
    raw_put(GRAY_CONCRETE, 98, 15, 12, 111, 15, 65)
    raw_put(LIGHT_GRAY_CONCRETE, 104, 15, 14, 137, 15, 167)
    raw_put(GRASS, 46, 15, 94, 91, 15, 147)
    # 부지 단계에서도 경사면을 만들어 바로 올라갈 수 있게 합니다.
    ramp_surface()


def ramp_height(x):
    travel = max(0, min(RAMP_LOW_X - RAMP_HIGH_X, x - RAMP_HIGH_X))
    return FIRST_FLOOR_TOP - Math.floor(travel * (FIRST_FLOOR_TOP - RAMP_LOW) / (RAMP_LOW_X - RAMP_HIGH_X))


def ramp_surface():
    # 정문을 통과해 안쪽으로 갈수록 높아지는 진입로. 상부는 1층 바닥과 동일.
    raw_put(AIR, 112, 6, 168, 229, 28, 185)
    for xx in range(112, 230):
        h = ramp_height(xx)
        raw_put(STONE, xx, 2, 168, xx, h - 1, 183)
        raw_put(GRAY_CONCRETE, xx, h, 168, xx, h, 183)
        raw_put(YELLOW_CONCRETE, xx, h, 171, xx, h, 171)
    # 건물 벽 쪽 높은 보행 띠는 공통 1층 바닥으로 이어집니다.
    raw_put(STONE_BRICKS, 124, 6, 184, 225, 14, 185)
    raw_put(LIGHT_GRAY_CONCRETE, 124, 15, 184, 225, 15, 185)
    # 별관 현관으로 올라가는 짧은 계단. 진입로 중앙 차선을 막지 않습니다.
    for north in range(176, 185):
        h = max(ramp_height(163), FIRST_FLOOR_TOP - (184 - north))
        raw_put(STONE_BRICKS, 160, 6, north, 167, h, north)
    # 정문 바깥 도로에서 낮은 문턱으로 오르는 4단 진입부
    for xx in range(230, 236):
        h = max(1, 5 - Math.floor((xx - 230) * 4 / 5))
        raw_put(STONE_BRICKS, xx, 2, 176, xx, max(2, h), 185)
        raw_put(GRAY_CONCRETE, xx, h, 176, xx, h, 185)
        raw_put(AIR, xx, h + 1, 176, xx, 8, 185)



def window_ew(x, floor_y, north):
    put(GREEN_CONCRETE, x, floor_y + 1, north, x + 4, floor_y + 3, north)
    put(GLASS, x + 1, floor_y + 1, north, x + 3, floor_y + 2, north)
    dot(GREEN_STAINED_GLASS, x + 2, floor_y + 2, north)


def window_ns(x, floor_y, north):
    put(GREEN_CONCRETE, x, floor_y + 1, north, x, floor_y + 3, north + 4)
    put(GLASS, x, floor_y + 1, north + 1, x, floor_y + 2, north + 3)
    dot(GREEN_STAINED_GLASS, x, floor_y + 2, north + 2)


def desk(x, floor_y, north):
    put(PLANKS_OAK, x, floor_y + 1, north, x + 1, floor_y + 1, north)
    dot(OAK_WOOD_SLAB, x, floor_y + 1, north - 1)


def wing_ew(x1, n1, x2, n2, floors):
    roof = 3 + floors * 4
    put(BRICKS, x1, 3, n1, x2, roof, n2)
    put(AIR, x1 + 1, 4, n1 + 1, x2 - 1, roof - 1, n2 - 1)
    for level in range(floors):
        fy = 3 + level * 4
        put(SANDSTONE, x1, fy, n1, x2, fy, n2)
        put(PLANKS_OAK, x1 + 1, fy, n1 + 1, x2 - 1, fy, n2 - 1)
        # 북쪽 복도, 남쪽 교실. 내부는 추정 배치입니다.
        put(WHITE_CONCRETE, x1 + 1, fy + 1, n2 - 4, x2 - 1, fy + 3, n2 - 4)
        for xx in range(x1 + 2, x2 - 4, 7):
            window_ew(xx, fy, n1)
            window_ew(xx, fy, n2)
        for xx in range(x1 + 1, x2 - 6, 8):
            if xx > x1 + 1:
                put(WHITE_CONCRETE, xx, fy + 1, n1 + 1, xx, fy + 3, n2 - 4)
            put(AIR, xx + 2, fy + 1, n2 - 4, xx + 3, fy + 2, n2 - 4)
            put(GREEN_CONCRETE, xx + 2, fy + 2, n1 + 1, xx + 5, fy + 2, n1 + 1)
            dot(GLOWSTONE, xx + 4, fy + 3, n1 + 5)
            if FURNITURE:
                desk(xx + 2, fy, n1 + 4)
                desk(xx + 5, fy, n1 + 4)
                desk(xx + 2, fy, n1 + 7)
        dot(GLOWSTONE, x2 - 3, fy + 3, n2 - 2)
        window_ns(x1, fy, n1 + 2)
        window_ns(x2, fy, n1 + 2)
    put(LIGHT_GRAY_CONCRETE, x1, roof, n1, x2, roof, n2)
    ring(WHITE_CONCRETE, x1, roof + 1, n1, x2, n2)


def wing_ns(x1, n1, x2, n2, floors):
    roof = 3 + floors * 4
    put(BRICKS, x1, 3, n1, x2, roof, n2)
    put(AIR, x1 + 1, 4, n1 + 1, x2 - 1, roof - 1, n2 - 1)
    for level in range(floors):
        fy = 3 + level * 4
        put(SANDSTONE, x1, fy, n1, x2, fy, n2)
        put(PLANKS_OAK, x1 + 1, fy, n1 + 1, x2 - 1, fy, n2 - 1)
        put(WHITE_CONCRETE, x2 - 4, fy + 1, n1 + 1, x2 - 4, fy + 3, n2 - 1)
        for north in range(n1 + 2, n2 - 4, 7):
            window_ns(x1, fy, north)
            window_ns(x2, fy, north)
        for north in range(n1 + 1, n2 - 6, 8):
            if north > n1 + 1:
                put(WHITE_CONCRETE, x1 + 1, fy + 1, north, x2 - 4, fy + 3, north)
            put(AIR, x2 - 4, fy + 1, north + 2, x2 - 4, fy + 2, north + 3)
            put(GREEN_CONCRETE, x1 + 1, fy + 2, north + 2, x1 + 1, fy + 2, north + 5)
            dot(GLOWSTONE, x1 + 5, fy + 3, north + 4)
            if FURNITURE:
                desk(x1 + 3, fy, north + 3)
                desk(x1 + 7, fy, north + 3)
    put(LIGHT_GRAY_CONCRETE, x1, roof, n1, x2, roof, n2)
    ring(WHITE_CONCRETE, x1, roof + 1, n1, x2, n2)


def stairs_tower(x1, n1, floors, white_front):
    # 폭 8, 깊이 12블록. 층마다 옆 통로를 통해 다음 계단으로 이동합니다.
    x2 = x1 + 7
    n2 = n1 + 11
    roof = 3 + floors * 4
    put(BRICKS, x1, 3, n1, x2, roof, n2)
    put(AIR, x1 + 1, 4, n1 + 1, x2 - 1, roof - 1, n2 - 1)
    for level in range(floors):
        fy = 3 + level * 4
        put(SANDSTONE, x1, fy, n1, x2, fy, n2)
        put(AIR, x1, fy + 1, n1 + 8, x1, fy + 2, n1 + 9)
        if not white_front:
            # 주차장 쪽 계단실의 둥근 창을 작은 십자형 테두리로 표현
            put(SANDSTONE, x1 + 2, fy + 2, n1, x1 + 4, fy + 2, n1)
            put(SANDSTONE, x1 + 3, fy + 1, n1, x1 + 3, fy + 3, n1)
            dot(GREEN_STAINED_GLASS, x1 + 3, fy + 2, n1)
            put(LIME_CONCRETE, x2, fy, n1, x2, fy, n1 + 2)
        dot(GLOWSTONE, x1 + 1, fy + 3, n1 + 9)
    # 2배 높이에서도 1블록씩 올라가는 실제 8단 계단입니다.
    for level in range(floors - 1):
        fy = 3 + level * 4
        raw_put(AIR, (x1 + zone_x + 2) * 2, (fy + 4) * 2 + zone_y, (n1 + 2) * 2, (x1 + zone_x + 5) * 2 - 1, (fy + 4) * 2 + zone_y + 1, (n1 + 6) * 2)
        for step in range(8):
            xx = (x1 + zone_x + 2) * 2
            nn = (n1 + 3) * 2 + step
            yy = (fy + 1) * 2 + zone_y + step
            raw_put(STONE_BRICKS, xx, yy, nn, xx + 5, yy, nn)
    put(LIGHT_GRAY_CONCRETE, x1, roof, n1, x2, roof, n2)
    if white_front:
        put(WHITE_CONCRETE, x2, 3, n1, x2, roof + 1, n2)
        put(CYAN_STAINED_GLASS, x2, 5, n1 + 3, x2, roof - 1, n1 + 8)
        put(WHITE_CONCRETE, x2, 5, n1 + 5, x2, roof, n1 + 5)
        for step in range(6):
            put(WHITE_CONCRETE, x1 - 1, roof + 1 + step, n1 + step, x2 + 1, roof + 1 + step, n1 + step)
            put(WHITE_CONCRETE, x1 - 1, roof + 1 + step, n2 - step, x2 + 1, roof + 1 + step, n2 - step)
    else:
        ring(WHITE_CONCRETE, x1, roof + 1, n1, x2, n2)
    put(AIR, x2, 4, n1 + 8, x2, 5, n1 + 9)
    put(STONE_BRICKS, x2 + 1, 3, n1 + 7, x2 + 2, 3, n1 + 10)


def gym():
    # 항공사진의 큰 회색 지붕 건물을 체육관 형태로 재현 (용도 추정)
    put(BRICKS, 6, 3, 92, 31, 11, 114)
    put(AIR, 7, 4, 93, 30, 10, 113)
    put(PLANKS_OAK, 7, 3, 93, 30, 3, 113)
    for xx in range(8, 29, 5):
        put(GREEN_STAINED_GLASS, xx, 8, 92, xx + 2, 10, 92)
        put(GREEN_STAINED_GLASS, xx, 8, 114, xx + 2, 10, 114)
    # 완만한 곡면을 여러 높이의 띠로 근사합니다.
    put(LIGHT_GRAY_CONCRETE, 5, 11, 91, 32, 11, 115)
    put(LIGHT_GRAY_CONCRETE, 7, 12, 91, 30, 12, 115)
    put(LIGHT_GRAY_CONCRETE, 11, 13, 91, 26, 13, 115)
    put(LIGHT_GRAY_CONCRETE, 16, 14, 91, 21, 14, 115)
    for north in range(93, 115, 5):
        put(WHITE_CONCRETE, 7, 12, north, 30, 12, north)
    ring(WHITE_CONCRETE, 10, 3, 96, 27, 110)
    put(WHITE_CONCRETE, 10, 3, 103, 27, 3, 103)
    put(AIR, 16, 4, 92, 21, 6, 92)
    for xx in range(10, 29, 8):
        put(GLOWSTONE, xx, 10, 98, xx + 1, 10, 108)


def roof_equipment(x, roof_y, north):
    put(WHITE_CONCRETE, x, roof_y + 1, north, x + 2, roof_y + 2, north + 2)
    dot(GRAY_CONCRETE, x + 1, roof_y + 3, north + 1)


def buildings():
    player.say("2/5 V2 건물: 모든 1층 바닥 Y +15")
    use_zone(0, 8)
    # 항공사진 기준 ㄷ자 본관: 세로동 + 양쪽 가로동
    wing_ns(6, 33, 21, 89, 5)
    wing_ew(6, 33, 49, 45, 5)
    wing_ew(6, 75, 51, 89, 5)
    # 겹치는 동들의 벽을 열어 층별로 연결합니다.
    for level in range(5):
        fy = 3 + level * 4
        put(AIR, 17, fy + 1, 42, 20, fy + 2, 48)
        put(AIR, 17, fy + 1, 72, 20, fy + 2, 78)
        put(AIR, 17, fy + 1, 84, 23, fy + 2, 87)
        put(AIR, 17, fy + 1, 40, 23, fy + 2, 43)
    stairs_tower(45, 33, 5, False)
    stairs_tower(48, 75, 5, True)
    # 주차장을 향한 외벽: 사진의 노란 패널과 파란 세로 기둥
    for xx in range(11, 42, 8):
        put(CYAN_CONCRETE, xx, 4, 32, xx, 21, 32)
        for level in range(5):
            put(YELLOW_CONCRETE, xx + 4, 4 + level * 4, 33, xx + 4, 6 + level * 4, 33)
    # 주차장 쪽 출입문, 중정 출입문
    put(AIR, 26, 4, 33, 29, 6, 35)
    put(STONE_BRICKS, 25, 3, 30, 30, 3, 32)
    put(WHITE_CONCRETE, 24, 7, 30, 31, 7, 33)
    put(AIR, 30, 4, 45, 33, 6, 45)
    put(AIR, 31, 4, 75, 34, 6, 75)
    # 별관: 병설유치원 표기가 있는 건물. 전체 용도/내부는 추정.
    use_zone(EXTRA_GAP, 8)
    wing_ew(52, 93, 97, 108, 4)
    stairs_tower(94, 94, 4, False)
    for level in range(4):
        fy = 3 + level * 4
        put(WHITE_CONCRETE, 97, fy, 94, 101, fy, 105)
    put(AIR, 70, 4, 93, 75, 6, 93)
    put(STONE_BRICKS, 69, 3, 91, 76, 3, 92)
    put(WHITE_CONCRETE, 68, 7, 90, 77, 7, 93)
    # 넓어진 간격을 높은 광장으로 연결. 경사로 위를 가로막지 않습니다.
    put(AIR, 52, 4, 95, 52, 6, 97)
    use_zone(0, 8)
    put(AIR, 44, 4, 89, 45, 6, 89)
    gym()
    for north in range(52, 71, 6):
        roof_equipment(9, 23, north)
        roof_equipment(14, 23, north)
    use_zone(EXTRA_GAP, 8)
    roof_equipment(61, 19, 103)
    roof_equipment(67, 19, 103)
    use_zone(0, 8)
    put(WHITE_CONCRETE, 34, 24, 79, 42, 26, 85)
    put(GRAY_CONCRETE, 33, 27, 78, 43, 27, 86)
    use_zone(0, 0)


def goal(north, back_north):
    # 골대 폭 8, 높이 4블록. 열린 면은 운동장 안쪽입니다.
    put(WHITE_CONCRETE, 75, 3, north, 75, 6, north)
    put(WHITE_CONCRETE, 82, 3, north, 82, 6, north)
    put(WHITE_CONCRETE, 75, 6, north, 82, 6, north)
    put(IRON_BARS, 75, 3, back_north, 82, 5, back_north)
    put(IRON_BARS, 75, 3, north, 75, 5, back_north)
    put(IRON_BARS, 82, 3, north, 82, 5, back_north)
    put(WHITE_CONCRETE, 75, 6, north, 75, 6, back_north)
    put(WHITE_CONCRETE, 82, 6, north, 82, 6, back_north)


def field():
    player.say("3/5 운동장: 80 x 134블록")
    use_zone(EXTRA_GAP, 0)
    put(AIR, 59, 3, 15, 98, 9, 81)
    put(SANDSTONE, 59, 1, 15, 98, 1, 81)
    put(SAND, 59, 2, 15, 98, 2, 81)
    ring(WHITE_CONCRETE, 63, 2, 20, 94, 76)
    put(WHITE_CONCRETE, 63, 2, 48, 94, 2, 48)
    ring(WHITE_CONCRETE, 69, 2, 20, 88, 29)
    ring(WHITE_CONCRETE, 69, 2, 67, 88, 76)
    for xx in range(-5, 6):
        for nn in range(-5, 6):
            radius2 = xx * xx + nn * nn
            if radius2 >= 19 and radius2 <= 27:
                dot(WHITE_CONCRETE, 79 + xx, 2, 48 + nn)
    dot(WHITE_CONCRETE, 79, 2, 48)
    goal(20, 18)
    goal(76, 78)
    field_access_stairs()
    use_zone(0, 0)


def tree(x, north, tall):
    put(LOG_OAK, x, 3, north, x, 3 + tall, north)
    put(LEAVES_OAK, x - 2, tall + 2, north - 2, x + 2, tall + 4, north + 2)
    put(LEAVES_OAK, x - 1, tall + 5, north - 1, x + 1, tall + 5, north + 1)
    # 줄기가 잎 속까지 이어져 잎이 떨어지지 않도록 합니다.
    put(LOG_OAK, x, 3, north, x, tall + 4, north)


def bench(x, north):
    put(PLANKS_OAK, x, 3, north, x + 3, 3, north)
    put(PLANKS_OAK, x, 4, north + 1, x + 3, 4, north + 1)


def car(x, north, color):
    put(color, x, 3, north, x + 2, 3, north + 4)
    put(GLASS, x, 4, north + 1, x + 2, 4, north + 3)
    dot(color, x + 1, 4, north + 2)
    dot(BLACK_CONCRETE, x, 3, north + 1)
    dot(BLACK_CONCRETE, x + 2, 3, north + 1)
    dot(BLACK_CONCRETE, x, 3, north + 3)
    dot(BLACK_CONCRETE, x + 2, 3, north + 3)


def fence_ns(x, n1, n2, height):
    put(IRON_BARS, x, 3, n1, x, 2 + height, n2)
    put(GREEN_CONCRETE, x, 3, n1, x, 3, n2)
    put(GREEN_CONCRETE, x, 2 + height, n1, x, 2 + height, n2)
    for idx in range(Math.floor((n2 - n1) / 6) + 1):
        north = n1 + idx * 6
        color = GREEN_CONCRETE
        if idx % 2 == 1:
            color = YELLOW_CONCRETE
        put(color, x, 3, north, x, 3 + height, north)


def fence_ew(x1, x2, north, height):
    put(IRON_BARS, x1, 3, north, x2, 2 + height, north)
    for idx in range(Math.floor((x2 - x1) / 6) + 1):
        xx = x1 + idx * 6
        color = GREEN_CONCRETE
        if idx % 2 == 1:
            color = YELLOW_CONCRETE
        put(color, xx, 3, north, xx, 3 + height, north)



def field_access_stairs():
    # 상부 회색 통로(Y15)와 낮은 운동장(Y5)을 연결하는 두 개의 계단.
    for north in range(64, 117, 52):
        for step in range(10):
            xx = 128 + step
            h = 14 - step
            raw_put(AIR, xx, h + 1, north, xx, 30, north + 7)
            raw_put(STONE_BRICKS, xx, 2, north, xx, h, north + 7)


def gates():
    # 설명상 남쪽인 정문: 운동장/경사로의 낮은 끝에 위치합니다.
    use_zone(EXTRA_GAP, 0)
    for north in range(84, 95, 10):
        put(STONE_BRICKS, 102, 3, north, 105, 6, north + 2)
        put(SANDSTONE, 101, 7, north - 1, 106, 7, north + 3)
        put(SANDSTONE, 102, 8, north, 105, 8, north + 2)
        put(BLACK_CONCRETE, 106, 4, north, 106, 5, north + 1)
    put(IRON_BARS, 104, 3, 87, 104, 5, 88)
    put(GREEN_CONCRETE, 104, 5, 87, 104, 5, 88)
    # 경비실도 공통 1층 높이로 만듭니다. 경사면 마감 후 마지막에 배치.
    # 설명상 동쪽 후문은 높은 주차장과 같은 바닥에 연결됩니다.
    use_zone(0, 10)
    for xx in range(47, 60, 11):
        put(STONE_BRICKS, xx, 3, 5, xx + 1, 6, 7)
        put(WHITE_CONCRETE, xx - 1, 7, 4, xx + 2, 7, 8)
        put(BLACK_CONCRETE, xx, 4, 4, xx + 1, 5, 4)
    raw_put(AIR, 98, 16, 8, 115, 24, 15)
    raw_put(GRAY_CONCRETE, 98, 15, 6, 115, 15, 15)
    use_zone(0, 0)


def walkway():
    # 붉게 표시한 통로: 원래 5칸을 2배로 + 추가 폭 20블록.
    # 건물과 운동장은 줄이지 않고 운동장을 바깥쪽으로 이동합니다.
    raw_put(LIGHT_GRAY_CONCRETE, 108, 15, 26, 137, 15, 167)
    use_zone(EXTRA_GAP, 10)
    for north in range(14, 74, 8):
        put(IRON_BARS, 54, 3, north, 54, 5, north)
        put(IRON_BARS, 58, 3, north, 58, 5, north)
    put(CYAN_STAINED_GLASS, 54, 6, 13, 58, 6, 73)
    put(CYAN_STAINED_GLASS, 55, 7, 13, 57, 7, 73)
    for north in range(14, 74, 4):
        put(IRON_BARS, 54, 6, north, 58, 6, north)
    # 화단과 기둥을 피해 쓸 수 있는 열린 통로가 별도로 남습니다.
    use_zone(0, 0)
    field_access_stairs()


def terraced_garden():
    # 정문에서 올라가는 방향의 왼쪽(north 감소 쪽) 옹벽을 따라 10단.
    # 풀과 꽃은 심어진 블록 바로 위 한 칸에 놓아 떨어지지 않습니다.
    for level in range(10):
        xa = 114 + level * 11
        xb = xa + 10
        top = 17 - level
        raw_put(STONE_BRICKS, xa, 6, 164, xb, top, 169)
        raw_put(DIRT, xa + 1, 6, 165, xb - 1, top - 1, 168)
        raw_put(GRASS, xa + 1, top, 165, xb - 1, top, 168)
        for xx in range(xa + 2, xb, 3):
            flower = POPPY
            if level % 3 == 1:
                flower = YELLOW_FLOWER
            if level % 3 == 2:
                flower = OXEYE_DAISY
            raw_put(flower, xx, top + 1, 167, xx, top + 1, 167)
            raw_put(FERN, xx + 1, top + 1, 166, xx + 1, top + 1, 166)
    # 건물 벽 아래에도 경사에 맞춘 화단을 이어 줍니다.
    # 현관 계단 x160..167과 경비실 앞은 비워 출입을 유지합니다.
    for level in range(9):
        xa = 124 + level * 10
        xb = xa + 8
        if xa < 160 and xb >= 160:
            xb = 159
        if xa <= 167 and xb > 167:
            xa = 168
        top = 16 - level
        raw_put(STONE_BRICKS, xa, 6, 180, xb, top, 183)
        raw_put(DIRT, xa + 1, 6, 181, xb - 1, top - 1, 182)
        raw_put(GRASS, xa + 1, top, 181, xb - 1, top, 182)
        for xx in range(xa + 1, xb, 3):
            flower = YELLOW_FLOWER
            if level % 2 == 0:
                flower = POPPY
            raw_put(flower, xx, top + 1, 182, xx, top + 1, 182)
            raw_put(FERN, xx, top + 1, 181, xx, top + 1, 181)


def guardhouse():
    # 모든 건물의 1층을 통일하라는 요청에 맞춰 경비실 바닥도 Y15입니다.
    # 높은 보행 띠에서 출입하며, 밑의 돌 기초는 낮은 정문 쪽에 드러납니다.
    raw_put(STONE_BRICKS, 216, 2, 176, 223, 13, 185)
    raw_put(WHITE_CONCRETE, 216, 14, 176, 223, 21, 185)
    raw_put(AIR, 217, 16, 177, 222, 20, 184)
    raw_put(GLASS, 223, 18, 178, 223, 20, 182)
    raw_put(GLASS, 216, 18, 178, 216, 20, 181)
    raw_put(AIR, 216, 16, 183, 217, 19, 185)
    raw_put(GRAY_CONCRETE, 215, 22, 175, 224, 23, 186)


def ramp():
    player.say("5/5 오르막·계단식 화단: 정문 +5 -> 모든 건물 1층 +15")
    ramp_surface()
    terraced_garden()
    # 오르막 상단과 본관 현관 앞을 같은 높이로 마감합니다.
    raw_put(LIGHT_GRAY_CONCRETE, 108, 15, 168, 113, 15, 175)
    guardhouse()
    use_zone(0, 0)


def details():
    player.say("4/5 넓은 통로 / 주차장 / 조경 / 정문·후문")
    # 낮은 운동장 경계
    use_zone(EXTRA_GAP, 0)
    fence_ns(103, 8, 83, 7)
    fence_ns(103, 98, 115, 4)
    fence_ew(60, 102, 6, 3)
    # 상부 교사동/주차장 경계
    use_zone(0, 10)
    fence_ns(3, 7, 116, 3)
    fence_ew(4, 46, 6, 3)
    fence_ew(4, 113, 116, 3)
    for xx in range(8, 49, 4):
        put(WHITE_CONCRETE, xx, 2, 10, xx, 2, 15)
        put(WHITE_CONCRETE, xx, 2, 23, xx, 2, 28)
    put(WHITE_CONCRETE, 8, 2, 10, 48, 2, 10)
    put(WHITE_CONCRETE, 8, 2, 28, 48, 2, 28)
    for idx in range(8):
        color = WHITE_CONCRETE
        if idx % 3 == 1:
            color = GRAY_CONCRETE
        if idx % 3 == 2:
            color = BLACK_CONCRETE
        car(9 + idx * 4, 11, color)
        if idx % 2 == 0:
            car(9 + idx * 4, 23, color)
    put(LIGHT_GRAY_CONCRETE, 33, 2, 47, 35, 2, 73)
    put(LIGHT_GRAY_CONCRETE, 23, 2, 58, 45, 2, 60)
    tree(27, 51, 4)
    tree(41, 51, 4)
    tree(27, 65, 5)
    tree(41, 64, 4)
    tree(28, 70, 3)
    bench(36, 53)
    bench(26, 61)
    for xx in range(37, 43, 5):
        for north in range(68, 74, 5):
            put(LOG_OAK, xx, 3, north, xx, 6, north)
    put(RED_CONCRETE, 36, 7, 67, 43, 7, 74)
    put(RED_CONCRETE, 38, 8, 69, 41, 8, 72)
    bench(38, 70)
    # 좁은 기존 통로의 화분을 치우고 새 넓은 통로 가장자리로 옮깁니다.
    for north in range(18, 74, 14):
        put(STONE_BRICKS, 52, 3, north - 1, 53, 3, north + 1)
        put(LEAVES_OAK, 52, 4, north - 1, 53, 4, north + 1)
        dot(LOG_OAK, 52, 4, north)
    for xx in range(43, 48, 2):
        put(IRON_BARS, xx, 3, 72, xx, 13, 72)
    put(WHITE_CONCRETE, 44, 11, 72, 46, 13, 72)
    dot(RED_CONCRETE, 45, 12, 72)
    dot(BLUE_CONCRETE, 45, 11, 72)
    use_zone(EXTRA_GAP, 0)
    for north in range(20, 82, 13):
        tree(101, north, 4)
    tree(96, 11, 5)
    tree(87, 10, 4)
    tree(77, 10, 4)
    tree(66, 10, 3)
    gates()
    walkway()
    use_zone(0, 0)


def run_job(part):
    global busy, cancelled, failure_count, camera_x, camera_n
    if busy:
        player.say("건축 중입니다. 중단하려면 stop을 입력하세요.")
        return
    if not origin_ready:
        set_origin()
    if not origin_ready:
        return
    busy = True
    cancelled = False
    failure_count = 0
    camera_x = 10000
    camera_n = 10000
    use_zone(0, 0)
    player.say("원당초 V2 건축 시작. 완료 안내까지 기다려 주세요.")
    if part == 0 or part == 1:
        prepare_site()
    if not cancelled and (part == 0 or part == 2):
        buildings()
    if not cancelled and (part == 0 or part == 3):
        field()
    if not cancelled and (part == 0 or part == 4):
        details()
    if not cancelled and (part == 0 or part == 4 or part == 5):
        ramp()
    busy = False
    use_zone(0, 0)
    if cancelled:
        if failure_count == 0:
            player.say("중단했습니다. school을 입력하면 같은 위치에서 다시 만듭니다.")
        return
    player.teleport(point(240, 2, 180))
    player.say("V2 완료! 정문에서 -X 방향으로 올라가세요. 전체: view / 오르막: slope")


def on_school():
    run_job(0)
player.on_chat("school", on_school)

def on_site():
    run_job(1)
player.on_chat("site", on_site)

def on_buildings():
    run_job(2)
player.on_chat("buildings", on_buildings)

def on_field():
    run_job(3)
player.on_chat("field", on_field)

def on_details():
    run_job(4)
player.on_chat("details", on_details)

def on_ramp():
    run_job(5)
player.on_chat("ramp", on_ramp)

def on_here():
    if busy:
        player.say("건축 중에는 기준점을 바꿀 수 없습니다.")
        return
    set_origin()
player.on_chat("here", on_here)

def on_stop():
    global cancelled
    if busy:
        cancelled = True
        player.say("중단 요청을 받았습니다.")
player.on_chat("stop", on_stop)

def on_front():
    if origin_ready and not busy:
        player.teleport(point(240, 2, 180))
        player.say("정문 쪽(설명상 남쪽)입니다. -X 방향으로 올라가세요.")
player.on_chat("front", on_front)

def on_back():
    if origin_ready and not busy:
        player.teleport(point(106, 16, 0))
        player.say("주차장 후문 쪽(설명상 동쪽)입니다. -Z 방향이 학교 안쪽입니다.")
player.on_chat("back", on_back)

def on_view():
    if origin_ready and not busy:
        player.teleport(point(244, 132, -6))
        player.say("학교 쪽 아래를 보세요. 크리에이티브 비행을 켜면 편합니다.")
player.on_chat("view", on_view)

def on_slope():
    if origin_ready and not busy:
        player.teleport(point(212, ramp_height(212) + 1, 178))
        player.say("-X 방향으로 걸으면 오르막 끝과 모든 건물의 공통 1층에 도착합니다.")
player.on_chat("slope", on_slope)

def on_help():
    player.say("전체: school / 부지: site / 건물: buildings / 운동장: field / 조경: details / 경사로: ramp")
    player.say("정문: front / 후문: back / 공중: view / 경사로 보기: slope / 기준점: here / 중단: stop")
player.on_chat("help", on_help)

player.say("원당초 VERSION 2 준비 완료! 새 빈 평지에서 school을 입력하세요.")
