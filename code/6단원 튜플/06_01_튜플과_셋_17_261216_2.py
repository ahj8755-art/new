# 튜플(tuple)
sensor = ("모터온도", 78)
print(sensor)
print(type(sensor))

one = (78,)  # 값이 하나일 때 ,가 있어야 튜플로 취급됨
not_tuple = 78

# 튜플 인덱싱
sensor = ("모터온도", 78, "C")
print(sensor[0])  # 모터온도
print(sensor[-1])  # C

# 튜플 슬라이싱
readings = (78, 80, 79, 95, 77)
print(readings[1:4])  # (80, 79, 95)
print(readings[:3])  # (78, 80, 79)
print(readings[2:])  # (79, 95, 77)

# 튜플 언패킹 (튜플의 각 값을 여러 변수에 한번에 할당)
a, b, c = (1, 2, 3)
print(a)
print(b)
print(c)
#! 변수와 튜플 원소의 개수가 일치하지 않으면 에러 발생
# a, b = (1, 2, 3)
# a, b, c = (1, 2)

# 튜플의 원본은 변하지 않는다.
sensor = ("모터온도", 78)
#! 튜플은 원본이 변하지 않기 때문에 변경 시도하면 에러 발생
# sensor[1] = 80

# 튜플 len(), count(), index()
status = ("정상", "정상", "경고", "정상", "경고")
print(len(status))  # 5
print(status.count("경고"))  # 2
print(status.index("경고"))  # 2

# 튜플 리스트
sensors = [
    ("모터온도", 78),
    ("베어링진동", 0.5),
    ("설비전류", 4.5),
    ("모터온도", 73),
    ("베어링진동", 0.5),
    ("설비전류", 4.5),
    ("모터온도", 80),
    ("베어링진동", 0.5),
    ("설비전류", 4.5),
]

# 튜플 리스트 처리
for name, value in sensors:
    if value > 75:
        print(name, "경고")

sensor = ("모터온도", 78, (3, 5))
# print(sensor[0][1])  # 터
# print(sensor[1][1])  #
print(sensor[2][1])  # 5

sensors = [(78, "모터온도"), (95, "베어링진동"), (32, "펌프압력")]
hot = sorted(sensors, reverse=True)
print(hot)

print("========set========")
# 집합(set) 만들기
ids = {"S01", "S02", "S01"}
print(ids)

logs = ["S01", "S02", "S01", "S03"]
unique = set(logs)
print(unique)

alerts = {"S01", "S02"}
alerts.add("S03")
print(alerts)

alerts.add("S01")
print(alerts)

print("S02" in alerts)  # True
print("S09" in alerts)  # False

# set 메서드
line_a = {"S01", "S02", "S03"}
line_b = {"S03", "S04"}

# union() 합집합 연산
unioned_line = line_a.union(line_b)  # * line_a | line_b로도 가능
print(unioned_line)  # {"S01", "S02", "S03", "S04"}

# intersection() 교집합 연산
inter_line = line_a.intersection(line_b)  # * line_a & line_b로도 가능
print(inter_line)  # {"S03"}

# difference() 차집합 연산
a_minus_b = line_a.difference(line_b)  # * line_a - line_b로도 가능
b_minus_a = line_b.difference(line_a)
print(a_minus_b)  # {"S01", "S02"}
print(b_minus_a)  # {"S04"}
