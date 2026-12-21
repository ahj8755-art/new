# ? 1. 조건에 맞는 값만 출력하기
print("=====1번=====")
temps = [25, 32, 28, 35, 19, 31, 27]

for temp in temps:
    if temp > 30:
        print(f"고온: {temp}")

# ? 2. 두 조건을 모두 만족하는 값 고르기
print("=====2번=====")
op_hours = [3, 8, 12, 6, 10, 4, 9, 5]

for hour in op_hours:
    if 5 <= hour <= 10:  # hour >= 5 and hour <= 10
        print(hour)

# ? 3. 조건에 맞는 값만 골라 평균 구하기
print("=====3번=====")
temps = [25, 32, 28, 36, 19, 31, 27]

high_sum = 0
count = 0
for temp in temps:
    if temp > 30:
        high_sum += temp
        count += 1
print(high_sum)
print(count)
print(f"고온 평균: {high_sum/count}")

# ? 4. 조건에 맞는 값으로 새 리스트 만들기
print("=====4번=====")
temps = [25, 32, 28, 35, 27, 31, 24, 33]
high_temps = []

for temp in temps:
    if temp > 30:
        high_temps.append(temp)

print(f"{high_temps} / 개수 {len(high_temps)}")

# ? 5. 값을 가공해 새 리스트 만들기
print("=====5번=====")
celsius_temps = [25, 26, 24, 28, 27]
fahrenheit_temps = []

for temp in celsius_temps:
    fahrenheit_temps.append(temp * 1.8 + 32)

print(fahrenheit_temps)

# ? 6. 센서 데이터 종합 분석하기
print("=====6번=====")
temps = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
total_sum = 0
high_temps = []
for temp in temps:
    total_sum += temp
    if temp > 30:
        high_temps.append(temp)

high_total_sum = 0
for temp in high_temps:
    high_total_sum += temp

len_high_temps = len(high_temps)
print(f"""전체 평균: {total_sum / len(temps)}
고온 개수: {len_high_temps}
고온 평균: {high_total_sum/len_high_temps}""")

print("=====6번 다른 풀이=====")
temps = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
total_sum = 0
high_total_sum = 0
len_high_temps = 0

for temp in temps:
    total_sum += temp
    if temp > 30:
        high_total_sum += temp
        len_high_temps += 1


print(f"""전체 평균: {total_sum / len(temps)}
고온 개수: {len_high_temps}
고온 평균: {high_total_sum/len_high_temps}""")
