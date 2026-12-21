# ? 1. 교통카드 잔액 갱신하기
# * 현재 잔액은 3,000원입니다. 카드 번호와 충전할 금액을 input()으로 각각 입력받으세요.
# * 1. 잔액 변수에 충전 금액을 더하고, 카드 번호와 충전 직후 잔액을 출력하세요.
# * 2. 같은 잔액 변수에서 버스 요금 1,500원을 빼고, 결제 후 잔액을 출력하세요.

###출력 결과(예시)###
# 카드 번호: 0084
# 충전 후 잔액: 8000
# 사용 후 잔액: 6500

wallet = 3000
card_number = input("카드번호를 입력해주세요: ")
charging = int(input("충전할 액수를 입력해주세요: "))
wallet += charging
print("카드 번호:", card_number)
print("충전 후 잔액:", wallet)

wallet -= 1500
print("사용 후 잔액:", wallet)


# ? 2. 두 영상의 재생 시간 합치기
# * 두 영상의 길이를 각각 초 단위의 정수로 입력받으세요.
# * 두 길이를 더한 뒤, 전체 재생 시간이 몇 분 몇 초인지 출력하세요.

###출력 결과(예시)###
# 영상 전체 길이: 2분 55초

video_seconds_1 = int(input("첫번째 영상 초 입력: "))
video_seconds_2 = int(input("두번째 영상 초 입력: "))
total_video_seconds = video_seconds_1 + video_seconds_2
total_minutes = total_video_seconds // 60
total_seconds = total_video_seconds % 60
message = "영상 전체 길이: " + str(total_minutes) + "분" + str(total_seconds) + "초"
print(message)


# ? 3. 평균 점수와 수료 여부 구하기
# * 필기 점수와 실습 점수를 각각 입력받으세요.
# * 두 점수에는 소수점이 있을 수 있습니다.
# * 1. 두 점수의 평균을 구해 출력하세요.
# * 2. 평균이 80점 이상이고 실습 점수가 70점 이상이면 수료입니다.
# * 3. 수료 여부를 True 또는 False로 출력하세요.

###출력 결과(예시)###
# 필기 점수: 97.5
# 실습 점수: 62.5
# 점수 평균: 80.0
# 수료 여부: False

written_score = float(input("필기 점수를 입력해 주세요: "))
practice_score = float(input("실습 점수를 입력해 주세요: "))
score_avg = (written_score + practice_score) / 2
is_completed = score_avg >= 80 and practice_score >= 70
print("필기 점수:", written_score)
print("실습 점수:", practice_score)
print("점수 평균:", score_avg)
print("수료 여부:", is_completed)
