temps = [25, 32, 28, 35, 27]
for t in temps:  # temps의 값을 반복마다 하나씩 t에 할당
    # t가 30초과일 때만 특정 경고 문구 출력
    if t > 30:
        print(t, "고온주의")
    # t가 30이하이면 아무 것도 하지 않음
"""
실행 결과
32 고온주의
35 고온주의
"""

temps = [25, 32, 28, 35, 19]
for t in temps:  # temps의 값을 반복마다 하나씩 t에 할당
    # t가 30이상일 때에는 특정 문구 출력
    if t >= 30:
        print(t, "고온")
    # t가 20 미만일 때에도 특정 문구 출력
    elif t < 20:
        print(t, "저온")
    # 20 =< t < 30 경우에는 아무것도 하지 않음
"""
실행 결과
32 고온
35 고온
19 저온
"""

temps = [25, 32, 28, 35, 27]
biggest = temps[0]  # 리스트의 첫 값으로 초기화
for t in temps:  # temps의 값을 반복마다 하나씩 t에 할당
    # 반복마다 t를 해당 시점의 biggest와 비교
    # t가 biggest보다 클 때만 biggest를 t로 교체
    if t > biggest:
        biggest = t
print(biggest)

# biggest 추적
# 반복회수 biggest
#     0       25
#     1       25
#     2       32
#     3       32
#     4       35
#     5       35
# 최종결과    35

temps = [25, 32, 28, 35, 27]
high = []  # 빈 리스트로 초기화
for t in temps:  # temps의 값을 반복마다 하나씩 t에 할당
    # t가 30초과일 때만 동작한다.
    if t > 30:
        high.append(t)  # 현재 반복 변수에 할당된 값을 high리스트에 추가
print(high)  # [32, 35]

# 리스트 중첩 케이스
my_list = [23.5, "asdf", True, [23, 23], (2, 3), print]
sensor = [[25, 26], [30, 31]]
print(sensor[0][1])  # 26
