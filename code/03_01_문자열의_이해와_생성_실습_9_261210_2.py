# ? 1. 여러 줄 문자열 만들기
# 가동 점검표
# 1. 온도 확인
# 2. 압력 확인
print("=====1번=====")
print("""가동 점검표
1. 온도 확인
2. 압력 확인""")
print("가동 점검표\n1. 온도 확인\n2. 압력 확인")

# ? 2. 설비 라벨 이어 붙이기
print("=====2번=====")
code = "PUMP_A"
status = "정상"
date = "2025-01-15"
print(code + " / " + status + " / " + date)

# ? 3. 설비 정보 카드 만들기
print("=====3번=====")
operation_time = 1200
message = (
    "설비: "
    + code
    + "\n상태: "
    + status
    + "\n가동: "
    + str(operation_time)
    + "시간"
    + "\n점검: "
    + date
)
print(message)
