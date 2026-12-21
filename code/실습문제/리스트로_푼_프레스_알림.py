# ? 02_01~06_02 종합 실습  |  문제 2. 프레스 알림 기준 비교  ★★★★☆

# * readings의 각 항목은 (설비 ID, Y축 진동값)입니다.
# * 진동값의 절댓값이 기준값을 초과하는 설비를 점검 대상으로 정합니다.
# * 진동값은 반올림하지 않습니다. 절댓값이 기준값과 같으면 제외합니다.
# * 기준값을 키로, 점검 대상 ID의 셋을 값으로 하는 딕셔너리를 만드세요.

# * 점검 대상과 실제 이상 설비 ID 셋(faults)을 비교해 다음 세 줄만 출력하세요.
# * 1~2행  0.20, 0.15 순으로 점검 대수, 점검 대상 중 이상 설비 대수, 놓친 이상 설비 ID 목록
# * 3행    기준을 0.20에서 0.15로 낮췄을 때 추가된 점검 대상 ID를 이상과 정상으로 구분한 목록
# * 기준값은 소수점 둘째 자리까지 표시하세요.

"""
[주어진 데이터의 예상 출력]
0.20 기준  점검 3대 / 발견 1대 / 놓친 설비 ['PRESS-11', 'PRESS-12']
0.15 기준  점검 5대 / 발견 2대 / 놓친 설비 ['PRESS-12']
추가 점검  이상 ['PRESS-11'] / 정상 ['PRESS-01']
"""

readings = [
    ("PRESS-01", -0.1764),
    ("PRESS-02", 0.1000),
    ("PRESS-03", 0.0103),
    ("PRESS-04", -0.0126),
    ("PRESS-05", 0.2451),
    ("PRESS-06", 0.2131),
    ("PRESS-07", -0.0220),
    ("PRESS-08", -0.0366),
    ("PRESS-09", 0.0883),
    ("PRESS-10", -0.5406),
    ("PRESS-11", -0.1504),
    ("PRESS-12", -0.0071),
]
current_limit = 0.20
new_limit = 0.15

# 실제 이상 설비 ID입니다. 나머지 설비는 정상입니다.
faults = {"PRESS-10", "PRESS-11", "PRESS-12"}

# ── 06_02 풀이 ────────────────────────────────────────────
# 주어진 변수를 사용하세요. 각 목록 안에서 설비 ID의 순서는 자유입니다.


# 0.20 기준
# 점검대상 거르기
check_list = []

for read in readings:
    id = read[0]
    value = read[1]
    if value >= 0:
        True
    else:
        value = -(value)
    if value > current_limit:
        check_list.append(id)


# # 이상 설비와 점검 리스트 비교
faults_list = list(faults)
detec_list = []
miss_list = []

for i in faults_list:
    if i in check_list:
        detec_list.append(i)
    else:
        miss_list.append(i)


# # 0.15기준
# # 점검대상 거르기
check_list_15 = []

for read in readings:
    id = read[0]
    value = read[1]
    if value >= 0:
        True
    else:
        value = -(value)
    if value > new_limit:
        check_list_15.append(id)


# # 이상 설비와 점검 리스트 비교
faults_list = list(faults)
detec_list_15 = []
miss_list_15 = []

for i in faults_list:
    if i in check_list_15:
        detec_list_15.append(i)
    else:
        miss_list_15.append(i)


# # 0.15에서 추가된 설비들 정상, 이상 판단
add_list = []
strange_list = []
ok_list = []

for j in check_list_15:
    if j not in check_list:
        add_list.append(j)

for k in add_list:
    if k in faults_list:
        strange_list.append(k)
    else:
        ok_list.append(k)

# # 결론
print(f"""0.20 기준 점검:{len(check_list)} / 발견:{len(detec_list)} / 놓친 설비:{miss_list}
0.15 기준 점검:{len(check_list_15)} / 발견:{len(detec_list_15)} / 놓친 설비:{miss_list_15}
추가 점검 이상:{strange_list} / 정상: {ok_list}""")

targets = {current_limit: set(check_list), new_limit: set(check_list_15),}
print(targets)

