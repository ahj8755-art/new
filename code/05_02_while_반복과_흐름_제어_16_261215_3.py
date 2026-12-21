# while 반복문
i = 0
while i < 5:
    print(i, "안녕하세요")
    i += 1

answer = 7
guess = 0
while guess != answer:
    guess = int(input("맞혀 보세요: "))
print("정답입니다!")

# break 사용법
for i in range(1, 11):
    if i == 5:
        break
    print(i)

j = 0
while True:
    print(j, "안녕하세요")
    j += 1
    if j >= 5:
        break

while True:
    guess = int(input("맞혀 보세요: "))
    if guess == 7:
        break
print("정답입니다!")

# continue 사용법
for i in range(1, 11):
    if i % 2 == 1:
        continue
    print(i)

# 반복문 속 조건 분기
temps = [75, 82, 85, 70, 78, 88, 79]
count = 0
is_found = False  # flag 초깃값 정의
for temp in temps:
    # 반복문 속에서 if문을 활용하여 조건에 따라 분기처리 가능
    if temp > 80:
        count += 1
        is_found = True  # 조건 만족 시 flag True로 재할당
        print("이상")
    else:
        print("정상")
print(count)

# 반복문이 끝난 다음 변경된 flag 활용 가능
if is_found:
    print("이상이 발견되었습니다. 점검이 필요합니다.")
else:
    print("설비가 정상입니다.")

max_value = 100
for i in range(4):
    input_value = int(input("숫자를 입력해주세요: "))
    if input_value > max_value:
        max_value = input_value
        print("최댓값이 갱신되었습니다.", max_value)
    else:
        print("최댓값이 유지됩니다.", max_value)
