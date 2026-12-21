# ? 1. 교통카드 잔액 갱신하기
# * 현재 잔액은 3,000원입니다.카드 번호와 충전할 금액을 input()으로 각각 입력받으세요.
# * 1. 잔액 변수에 충전 금액을 더하고, 카드 번호와 충전 직후 잔액을 출력하세요.
# * 2. 같은 잔액 변수에서 버스 요금 1,500원을 빼고, 결제 후 잔액을 출력하세요.

charging_before_money = 3000
cardnum = int(input("당신의 카드번호는?: "))
chargingmoney = float(input("충전하실 금액은 얼마입니까?: "))
present_money = charging_before_money + chargingmoney
present_money2 = charging_before_money - 1500
print("카드번호: "+str(cardnum))
print("충전 후 잔액: "+str(present_money))
print("사용 후 잔액: "+str(present_money2))

###출력 결과(예시)###
# 카드 번호: 0084
# 충전 후 잔액: 8000
# 사용 후 잔액: 6500


# ? 2. 두 영상의 재생 시간 합치기
# * 두 영상의 길이를 각각 초 단위의 정수로 입력받으세요.
# * 두 길이를 더한 뒤, 전체 재생 시간이 몇 분 몇 초인지 출력하세요.

###출력 결과(예시)###
# 영상 전체 길이: 2분 55초
time1 = int(input("영상 길이는?: "))
time2 = int(input("영상 길이는?: "))
total_time = time1 + time2
minute = total_time//60
second = total_time%60
print("영상 전체 길이: " +str(minute)+"분"+str(second)+"초")


# ? 3. 평균 점수와 수료 여부 구하기
# * 필기 점수와 실습 점수를 각각 입력받으세요.
# * 두 점수에는 소수점이 있을 수 있습니다.
# * 1. 두 점수의 평균을 구해 출력하세요.
# * 2. 평균이 80점 이상이고 실습 점수가 70점 이상이면 수료입니다.
# * 3. 수료 여부를 True 또는 False로 출력하세요.

test1 = float(input("필기 점수는?: "))
test2 = float(input("실기 점수는?: "))
avg = (test1+test2)/2
course_pass = avg>=80 and test2>=70
print("필기 점수는?: "+str(test1))
print("실기 점수는?: "+str(test2))
print("평균은?: "+str(avg))
print("수료여부?: "+str(course_pass))
###출력 결과(예시)###
# 필기 점수: 97.5
# 실습 점수: 62.5
# 점수 평균: 80
# 수료 여부: False
