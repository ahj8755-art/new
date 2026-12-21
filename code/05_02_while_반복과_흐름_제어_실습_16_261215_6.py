# ? 1. while 목표값 도달까지 반복하기
answer = 7
input_answer = 100

while input_answer != answer:
    input_answer = int(input("정답을 입력해주세요: "))
print("정답입니다!")

# ? 2. 플래그로 조건 만족 값 검색하기
is_found = False
for i in range(5):
    input_v = int(input("측정값 입력: "))
    if input_v > 80:
        is_found = True
        break

if is_found:
    print("발견")
else:
    print("없음")
