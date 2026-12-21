# input 함수
name = input("이름을 입력하세요:")  # * 괄호 안에 안내문구 넣기
print(name)

# input 함수의 결과는 항상 문자열
age = input("나이를 입력하세요:")
print(type(age))

# 다양한 형변환
# int -> others
int_number = 30
print("=====int -> float=====")
print(float(int_number))
print(type(float(int_number)))

print("=====int -> str=====")
print(str(int_number))
print(type(str(int_number)))

# float -> others
float_number = 33.3
print("=====float -> int=====")
print(int(float_number))
print(type(int(float_number)))

print("=====float -> str=====")
print(str(float_number))
print(type(str(float_number)))

# str => others
str_int_number = "40"
str_float_number = "44.4"
print("=====str(int) -> int=====")
print(int(str_int_number))
print(type(int(str_int_number)))

print("=====str(float) -> int=====")
# print(int(str_float_number))
#! 정수 형태와 완전히 같은 문자열만 변경 가능
#! 실수 모양, 다른 일반 글자는 정수형으로 변경 불가

print("=====str(int) -> float=====")
print(float(str_int_number))
print(type(float(str_int_number)))

print("=====str(float) -> float=====")
print(float(str_float_number))
print(type(float(str_float_number)))

#! 숫자가 아닌 다른 문자들은 숫자형(정수, 실수)로 변경 불가
# print(int("안녕하세요"))
# print(float("안녕하세요"))

# 입력값 정수로 변환 후 계산
age = int(input("나이를 입력해주세요:"))
print("내년 나이:", age + 1)

# 정수를 문자열로 변환 후 계산
# 원하는 결과 => 나이: 25
age = 25
print("나이:", 25)
message = "나이: " + str(age)  # "25"
print(message)

# 여러개 입력받아서 변환한 뒤 계산하기
a = int(input("수1:"))
b = int(input("수2:"))
print("합:", a + b)
