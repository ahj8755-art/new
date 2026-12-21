# sensors = ("motor",55)
# print(len(sensors))

# status = ("정상","정상","경고","정상")
# print(len(status))

# ensors = [("모터온도", 78),("베어링진동", 0.5),]
# print(len(sensors))


# 실습 1
sensor = ("모터온더",78)
print(sensor[0])
print(sensor[1])
name,value = sensor
print(sensor_name,measur)

# 실습 2
sensors = [("모터온도",23),("엔진온돈",99),("냉각온도",24)]
for name,value in sensors:
    print(name)
    print(value)
    if value>90:
        print(f"{name} 경고")

# 실습 3
sensors = [("모터온도",23,(6,4)),("엔진온돈",99,(3,5)),("냉각온도",24,(4,3))]
for name, value, coordinate in sensors:
    print(f"{name}의 x좌표는{coordinate[0]}이고 y좌표는 {coordinate[1]}")
    if coordinate[0]<=5:
        print(f"x<=5이하 센서만:{name}")