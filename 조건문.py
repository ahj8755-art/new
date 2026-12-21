# # 실습1
# # print('===================1번===================')
# # age = int(input("나이를 입력하세요: "))
# # if age >= 19:
# #     print("성인입니다")
# # else:
# #     print("미성년자입니다")

# # 실습2
# # print('===================2번===================')
# # temp = int(input("온도를 입력하세요: "))
# # if temp>80:
# #     print("위험")
# # elif temp>60:
# #     print("주의")
# # else:print("정상")

# # 실습3
# # print('===================3번===================')
# # temp = int(input("온도를 입력하세요: "))
# # if temp>=80:
# #     print("위험")
# # elif temp>60:
# #     print("주의")
# # else:print("정상")

# # 싧습4 
# # print('===================4번===================')
# # id = input("아이디를 입력하세요: ")
# # pw = input("비밀번호를 입력하세요: ")
# # if id == "admin" and pw == "1234":
# #     print("로그인 성공")
# # else:
# #     print("로그인 실패")

# # 실습 5
# # print('===================5번===================')
# # tem =float(input("온도를 입력하세요: "))
# # vib =float(input("진동을 입력하세요: "))
# # elec =float(input("전류를 입력하세요: "))
# # if tem >80 or vib>4.0:
# #     print("위험:즉시 정지")
# # elif elec>60 and tem>70:
# #     print("주의: 부하 점검")
# # elif vib>2.5:
# #     print("주의: 진동 관찰")
# # else: 
# #     print("정상")

# # 실습 6
# # print('===================6번===================')
# # temp = int(input("온도: "))
# # if temp >= 90:
# #     print("위험")
# # elif temp >= 70:
# #     print("주의")
# # else:
# #     print("정상")

# # 실습7
# print('===================7번===================')
# log = input("로그를 입력하세요: ")
# refined_log = log.strip().upper()
# if refined_log.startswith("ST=")==False:
#     print(" 형식 오류")
# else:
#     status=refined_log[3:].strip()
#     if status == "NORMAL":
#         print("정상")
#     elif status == "WARN" or status == "WARNING":
#         print("주의")
#     elif status == "":
#         print("미입력")
#     else:
#         print("미등록")


# status1 = "WARNING"
# match status1:
#     case "NORMAL":
#         print("정상")
#     case "WARN" | "WARNING":
#         print("주의")
#     case _:
#         print("미등록")

list1 = [2,4,5]
list2 = [3,4]
list1.append(list1)