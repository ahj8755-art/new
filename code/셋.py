# ? 4. 셋으로 중복 센서 제거하기

# logs = ["S01", "S02", "S01", "S03", "S02"]

# set_logs = set(logs)
# print(set_logs)
# set_logs = sorted(set_logs)
# print(set_logs)
# print(len(set_logs))
# ? 5. 두 라인의 센서 구성 비교하기

# line_a = {"S01", "S02", "S03", "S05"}

# line_b = {"S03", "S04", "S05"}
# print(line_a.union(line_b))
# print(line_a.intersection(line_b))
 

# # ? 6. 두 시점의 이벤트 센서 추적하기

yesterday = {"S01", "S02", "S03"}

today = {"S02", "S03", "S05"}
print(today.difference(yesterday))
print(today.intersection(yesterday))


