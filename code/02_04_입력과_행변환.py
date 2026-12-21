
print("-----------------실습1-------------------")
name = input("이름: ")
print("안녕하세요 "+ name +"님")

# 실습2
print("-----------------실습2-------------------")
year = int(input('태어난 년도:'))
age = 2026 - year
print("당신의 나이는: ", age)

# 실습 3
print("-----------------실습3-------------------")
country = input("태어난 국가: ")
region = input("태어난 지역: ")
print(country+"의 "+region+"에서 거주하시는 군요!")

# 실습 4
print("-----------------실습4-------------------")
num1 = int(input("첫번쨰 숫자: "))
num2 = int(input("두번쨰 숫자: "))
print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1/num2)
print(num1//num2)
print(num1%num2)

# 실습 5
print("-----------------실습5-------------------")
temp = float(input("현재 온도는?: "))
print("80이 초과하다면 True: ",temp>80)

# 실습 6
print("-----------------실습6-------------------")
score1 = float(input("당신의 점수는?: "))
score2 = float(input("당신의 점수는?: "))
score3 = float(input("당신의 점수는?: "))
avg = (score3+score2+score1)/3
print("세 학생의 평균 점수는: ",(score1+score2+score3)/3)
print("60 이상?", avg >= 60)