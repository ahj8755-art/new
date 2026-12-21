# ? 1. 여러 자료형 변수 만들기
print("======1번======")
count = 7
temp = 36.5
name = "토드"
is_ok = False
print(count, temp, name, is_ok)

# ? 2. type()으로 자료형 확인하기
print("======2번======")
print(type(count))
print(type(temp))
print(type(name))
print(type(is_ok))

# ? 3. 자료형 맞히기 퀴즈
print("======3번======")
print(type(100))  # int
print(type(100.0))  # float
print(type("100"))  # str

# ? 4. 문자열 숫자와 숫자 비교하기
print("======4번======")
print(15 + 25)  # 40
print("15" + "25")  # 1525
print(156 + 324)  # 480
print("156" + "324")  # 156324

# ? 5. bool 값 만들어서 확인하기
print("======5번======")
print(3 > 2)  # True
print(5 == 5)  # True
print(type(3 > 2))  # bool

# ? 6. 변수의 자료형 변경하기
print("======6번======")
number = 50
print(type(number))  # int

number = 50.0
print(type(number))  # float

number = "50.0"
print(type(number))  # str

# ? 7. 직접 자료형 표현하기
device_temp = 62.3
check_count = 7
device_name = "설비A"
is_normal = True
