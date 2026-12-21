# values = {"모터온도": 95,"압력": 88}  
# limits = {"모터온도": 90,"압력": 90}
# for name, value in values.items():   #튜플로 반환
#     if value > limits[name]:         # 온도가 한계온도보다 높으면 경고   
#         print(name, "경고")


# 실습 1
# sensors = {"모터온도": 78, "진동": 0.5}
# print(sensors["모터온도"])
# sensors["모터온도"]=88
# sensors["엔진온도"]=50
# print(sensors)
# print(sensors.get("냉각온도"))
# print("모터온도" in sensors)

# 실습 2
# sensors = {"모터온도": 78, "진동": 0.5}
# new = {"엔진온도": 89, "냉각온도":15}
# sensors.update(new)
# print(sensors)
# del sensors["모터온도"]
# print(sensors)
# print(len(sensors))

# 실습 3
# sensors = {"모터온도": 78, "진동": 0.5,"엔진온도": 89, "냉각온도":15}
# mean = sum(sensors.values())/len(sensors)
# start = 0
# high_value = 0
# for name, value in sensors.items():
#     if value>start:
#         start = value
#         high_value = name
# print(f"평균:{mean} / 최댓값 센서:{high_value},{start}")


# 실습 4
# names = ["모터온도","진동","압력"]
# values = [78, 0.5, 95] 
# sensors = dict(zip(names, values))
# print(sensors)
# for key, value in sensors.items():
#     print(key,value)

# 실습 5
# sensors = {"모터온도": 78, "진동": 0.5,"엔진온도": 89, "냉각온도":15}
# limit = {"모터온도": 90, "진동": 1,"엔진온도": 80, "냉각온도":10}

# limit_over = []
# for name, value in sensors.items():
#     if value > limit[name]:
#         limit_over.append(name)
# print("경고 센서: ", limit_over)

# 실습 6
plant = {"1번모터": {"온도": 78,"상태": "정상"},"2번펌프": {"압력": 95,"상태": "경고"},}
print(plant["2번펌프"]["압력"])
for name, info in plant.items():
    if info["상태"] == "경고":
        print(f"{name}  점검 필요")

# 실습 7
# list1 = ["온도,78.0","압력,95.0","진동,0.5"]
# new_dict = {}

# for i in list1:
#     name = i.split(",")[0]
#     value = i.split(",")[1]
#     new_dict[name] = float(value)
# print(new_dict) 

# 실습 8
sensors = {"모터온도": 78, "진동": 0.5,"엔진온도": 89, "냉각온도":15}
limit = {"모터온도": 90, "진동": 1,"엔진온도": 80, "냉각온도":10}

mean = sum(sensors.values())/len(sensors)
over_list = []

for name, value in sensors.items():
    if value > limit[name]:
        over_list.append(name)
over_set = set(over_list)
print(sorted(over_set))