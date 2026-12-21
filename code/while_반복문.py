# 실습 1

goal = 7
start = 100
count = 0
# while start != goal:
#     start = int(input("정답을 입력하세요"))
#     count += 1
# print(f"{goal}을 맞힐 때까지 {count}번 반복하여 정답입니다!")

while True:
    start = int(input("정답을 입력하세요"))
    count += 1
    if start == goal:
        break
print(f"{goal}을 맞힐 때까지 {count}번 반복하여 정답입니다!")

# 실습 2
found = False
for v in [34,56,78,96,46,86]:
    if v > 80:
        found = True
        break
if found == True:
    print("찾음")
else: 
    print("정상")