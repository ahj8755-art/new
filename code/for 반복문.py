# 실습 1

# N = int(input("정수를 입력하세요: "))
# for i in range(0,N+1,2):
#     print(f"짝수 {i}")

# N = int(input("정수를 입력하세요: "))
# for i in range(N+1,1,-1):
#     print(f"역순 {i}")

# 실습2
# N = int(input("정수를 입력하라: "))
# total = 0
# for i in range(1,N+1):
#     total +=i
# print(total)

# 실습 3
# for i in range(2,10):
#     for j in range(1,10):
#         print(f"{i}x{j}={i*j}")
#         print("==============")

# 실습 4
N = int(input("몇번 측정할까요?: "))
count = 0
for i in range(1,N+1):
    measur = int(input("측정값은?: "))
    if measur>80:
        count += 1
print(f"초과 개수: {count}")