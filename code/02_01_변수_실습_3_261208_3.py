# ? 1. 변수 만들고 출력하기
temp = 25  # 센서A에서 수집한 섭씨온도
print("1번:", temp)

name = "센서A"
print("1번:", name)

# ? 2. 앞 코드 수정하기
temperature = 30
print(temp)
print("2번:", temperature)

# ? 3. 직접 변수 만들어서 출력하기
my_number = 99
print("3번:", my_number)

mood = "힘듦"
print("3번:", mood)

# ? 4. 나이, 점수, 개수 변수로 표현
print("====4번====")
age = 25  # 내가 되고 싶은 나이
label = "나이"
print(label)
print(age)

# ? 5. 변수 값 바꿔가며 추적하기
print("====5번====")

x = 10
print(x)  # 10

x = x + 5  # => 15
print(x)  # 15

x = x * 2  # => 30
print(x)  # 30

# ? 6. 두 변수 값 옮기고 바꾸기
print("====6번====")
a = 100
b = a
a = 999
print(a)  # 999
print(b)  # 100

# ? 7. 일부러 오류 내고 고치기
print("====7번====")
# print(count) #! 변수 할당 전에 사용하면 NameError

count = 25
print(count)  # 25
# print(Count)  #! 소문자와 대문자는 다르게 취급

Count = 250
print(Count)  # 250

# ? 8. 주석으로 변수 설명 달기
# * 위쪽 문제에 주석 달기
# * 주석 처리를 한 부분은 코드로 실행되지 않음

# ? 9. 값 예측해보기
print("====9번====")
x = 5
print(x)  # 5
x = 10
print(x)  # 10
x = x + 1
print(x)  # 11

# ? 10. 정보 카드 만들기
print("====10번====")
eq_name = "센서A"
eq_temp = 25
eq_count = 6
# ====== 센서A 6 번째 점검 ======
# 온도(섭씨): 25
print("======", eq_name, eq_count, "번째 점검 ======")
print("온도(섭씨):", eq_temp)

# ? 11. 변수 이름 의미 있게 다듬기
# * 변수 이름은 어떤 값인지 알아볼 수 있게 짓기
# * 이름 규칙은 snake_case 준수하기
## bad case (변수 이름으로 값의 의미를 추정할 수 없음)
p = 23.1
l = 43
## good case (변수 이름이 값의 의미를 잘 드러냄)
device_temp = 23.1
sencor_count = 43

# ? 12. 한 줄에 변수 여러개 만들기
print("====12번====")
x, y, z = 1, 2, 3
# a, b, c = 4, 5  #! 변수와 값의 개수를 맞추지 않으면 에러 발생
width, height = 4, 3
print(width)  # 4
print(height)  # 3
print(width * height)  # 사각형 넓이 = 12
