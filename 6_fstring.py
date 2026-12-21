name = "홍길동"
currnet_year  = 2025
birth_year = 2000
old_ver = name + "님의 현재 나이는"+ str(currnet_year-birth_year)+"입니다."
new_ver = f"{name}님의 현재 나이는 {currnet_year-birth_year}입니다."
print(old_ver)
print(new_ver)

# 실습1
machine = "pump_A"
temp = 87
print(f"설비{machine},온도{temp}")

# 실습2
score1 = 77
score2 = 93
score3 =88
print(f"평균 {(score1+score2+score3)/3}")

# 실습3
measure = 87.456
print(f"{measure:.1f}/{measure:.2f}")

# 실습4
record = " 5,sensor_2 ,WARNING, 0.78912 "
modified_record = record.strip().split(",")
sensor = modified_record[1].strip()
status = modified_record[2].strip().lower()
value = float(modified_record[3].strip())
print(f"{sensor}상태 {status},측정값 {value:.2f}")