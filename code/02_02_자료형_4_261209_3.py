# 정수형 (int)
count = 0
age = 27
minus = -3
print("정수형 타입:", type(count))  # int

# 실수 (float)
temp = -25.5
height = 173.50123
zero = 0.0
print("실수형 타입:", type(zero))  # float

# 문자열 (str)
name_a = "센서A"
name_b = "센서B"
empty = ""
space = " "
not_number = "1234"
never_number = "123"
print(not_number + never_number)  # 숫자라면 1357, 문자열이라면 1234123
print("문자열 타입:", type(empty))  # str

# 불리언 (bool)
is_ok = True
is_possible = False
# not_bool = true #! 대문자 아닌 소문자로 시작하면 bool 아님!
string_is_not_bool = "True"  #! 따옴표를 씌우면 bool아니고 str이다.
print("불리언 타입:", type(is_possible))  # bool

# bool은 비교 연산의 결과
print(3 > 2)  # True
print("안녕" == "hello")  # False

# 자료형(type) 불일치 케이스
# print(3 + "5") #! 자료형이 일치하지 않으면 연산 불가!
print(3 + 5.0)  # * 정수형과 실수형만 서로 연산 가능.

# 실수의 소수점 연산 특이케이스
# * 실수의 소수점 연산은 추가로 처리가 필요함
print(0.1 + 0.2)  # 0.30000000000000004
