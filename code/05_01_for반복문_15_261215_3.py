# range 확인
numbers = range(5)
print(numbers)
print(type(numbers))
print(numbers[0])
print(numbers[-1])

# for문
print("=====for문 시작=====")
for number in range(3):
    print("안녕하세요")

total = 0
for i in range(1, 6):
    total += i
    print(f"{i}바퀴 째: {total}")

"""
반복문 전: total: 0
첫바퀴: i = 1 , total: 1
두바퀴: i = 2 , total: 3
세바퀴: i = 3 , total: 6
...
...
total: 15
"""
rand_nums = [1, 67, 7, 2, 4, 8, 15, 9, 2, 4]

# 조건에 맞는 값 개수 세기
count = 0
for i in rand_nums:
    if i > 5:
        count += 1
print("5보다 큰 숫자 개수:", count)  # 5

# 평균 구하기
sum = 0
len_rand_num = len(rand_nums)
for i in rand_nums:
    sum += i
if len_rand_num > 0:  # 분모가 0인 경우의 에러를 방지하기 위한 방어 코드
    print("평균:", sum / len_rand_num)

# enumerate() 활용
enum = enumerate(rand_nums)
print(enum)
print(type(enum))

for i, v in enum:
    print(i, v)

# 반복문으로 문자열 채우기
line = ""
for i in rand_nums:
    if i > 5:
        line += "*"
print(line)  # *****

# 구구단 만들기
for dan in range(2, 5):  # 3번 반복
    for i in range(1, 10):  # 9번 반복
        print(f"{dan} x {i} = {dan*i}")
    print("-" * 10)


