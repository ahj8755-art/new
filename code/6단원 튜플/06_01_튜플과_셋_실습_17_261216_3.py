# ? 1. 센서를 튜플로 묶고 꺼내기
sensor = ("모터온도", 78)
name, value = sensor
print(sensor)
print(sensor[0])
print(sensor[1])
print(name, value)

# ? 2. 튜플 리스트를 반복 처리하기
sensors = [
    ("모터온도", 78),
    ("베어링진동", 0.5),
    ("설비전류", 4.5),
    ("회전속도", 95),
    ("펌프압력", 100),
]

for name, value in sensors:
    print(f"센서이름: {name}, 값:{value}")
    if value > 90:
        print(name, "경고")

# ? 3. 중첩 튜플로 센서 위치 관리하기
sensors = [
    ("모터온도", 78, (-1, 1)),
    ("베어링진동", 0.5, (3, 5)),
    ("설비전류", 4.5, (3, 9)),
    ("회전속도", 95, (6, 2)),
    ("펌프압력", 100, (8, 7)),
]

target = "- x<=5 센서 목록 -"
for name, val, loc in sensors:
    x_loc = loc[0]
    print(f"센서이름: {name}, 위치: x좌표{x_loc}, y좌표{loc[1]}")
    if x_loc <= 5:
        target += "\n"
        target += name
print(target)

# ? 4. 셋으로 중복 센서 제거하기
logs = ["S01", "S02", "S01", "S03", "S02"]
unique = set(logs)
print(sorted(unique))
print("종류 수:", len(unique))

# ? 5. 두 라인의 센서 구성 비교하기
line_a = {"S01", "S02", "S03", "S05"}
line_b = {"S03", "S04", "S05"}
print(line_a | line_b)
print("공통: ", line_a & line_b)
print("A만: ", line_a - line_b)
print("B만: ", line_b - line_a)

# ? 6. 두 시점의 이벤트 센서 추적하기
yesterday = {"S01", "S02", "S03"}
today = {"S02", "S03", "S05"}

print("신규 이상:", today - yesterday)
print("지속 이상:", today & yesterday)
