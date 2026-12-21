# temps = [25, 32, 28, 35, 27]
# for t in temps:
#     if t > 30:
#         print(t,"고온 주의")


# temps = [25, 32, 28, 35, 19]
# for t in temps: # 25부터 차례대로 스타트
#     if t >= 30: # 25는 30보다 작으므로 패스
#         print(t,"고온")
#     elif t < 20: # 25는 20보다 크므로 패스... 즉, 25는 어디에도 속하지 않음. 32는 고온,19는 저온
#         print(t,"저온")


# temps = [25, 32, 28, 35, 27] 
# biggest = temps[0] #일단 25로 맞추고
# for t in temps: #25부터 차례대로 투입
#     if t > biggest: # 25는 25보다 크지 않으므로
#         biggest = t # 여전히 biggest = 25 , 위로 올라가서 32 투입... 반복
# print(biggest) 

# temps = [25, 32, 28, 35, 27]
# high = []
# for t in temps:
#     if t > 30:
#         high.append(t)
# print(high) # [32, 35]

# 반복횟수= 1<t=25>high=[]
# 반복횟수= 2<t=32>high=[32]
# 반복횟수= 3<t=28>high=[32]
# 반복횟수= 4<t=35>high=[32,35]
# 반복횟수= 5<t=27>high=[32,35]

# 실습 1
# temps = [25, 32, 28, 35, 19, 31, 27]
# for i in temps:
#     if i>=30:
#         print(f"고온:{i}")

# 실습 2
# times = [3, 8, 12, 6, 10, 4, 9]
# for j in times:
#     if 5<=j<=10:
#         print(j)

# 실습 3
# temps1 = [31, 38, 12, 6, 10, 4, 9]
# total = 0
# count = 0

# for k in temps1:
#     if k > 30:
#         total += k
#         count += 1
# print(f"고온 평균:{total/count}")

# 실습 4
# temps2 = [25, 32, 28, 35, 27, 31, 24, 33]
# new = []
# for i in temps2:
#     if i > 30:
#         new.append(i)
# print(new)
# print(len(new))


# 실습 5
# temps3 = [25, 26, 24, 28, 27]
# empty = []
# for i in temps3:
#     f_temp = i*1.8+32
#     empty.append(f_temp)
# print(empty)

# 실습 6
temps4 = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
empty = []
total = 0

for i in temps4:
    total += i
    if i>30:
        empty.append(i)
        
mean = total/len(temps4)
high_temp = sum(empty)/len(empty)

print(f"전체 평균: {mean} / 고온갯수: {len(temps4)} / 고온 평균: {high_temp}")