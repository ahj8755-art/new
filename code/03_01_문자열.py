notice = """설비 점검 안내
1. 전원 확인
2. 센서 점검
3. 도레미파솔라시도"""

print(notice)

# 이스케이프 문자
message = "안녕하세요 \n주문 좀 할게요 \t감자튀김은 짭잘하게"
print(message)


# 따움표 안에 따움표 삽입 방법
print("안녕하세요 저는 \"박민주\"와 연애합니다")

# \ 역슬래쉬를 표현할려면
a = "a\\b"
print(a)

# 실습 1
print("""가동 점검표
1. 온도 확인
2. 압력 확인
""")

# 실습 2
# PUMP_A / 정상 / 2025-01-15
code = 'pump-A'
status = "정상"
date = "2025-01-15"
total = code +"\\"+ status +"\\"+date
print(total)

# 실습 3
#코드·상태·가동시간(int)·점검일을 변수로 각자 선언→ 한 번의 출력을 여러줄의 문자열로 보이도록 구성

code1 = "PUMP_A"
status1 = "정상"
running_time = "1200시간"
check_date = "2025-01-15"
total1 = code1+"\n"+status1+"\n"+running_time+"\n"+check_date
print(total1)

code1 = "PUMP_A"
status1 = "정상"
running_time = 1200
check_date = "2025-01-15"

total1 = ("코드: " + code1 + "\n" + "상태: " + status1 + "\n"+ "가동시간: " + str(running_time) + "시간\n" + "점검일: " + check_date)
print(total1)