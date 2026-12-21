# 삼중 따옴표 (여러줄 문자열)
notice = """설비 점검 안내
1. 전원 확인
2. 센서 점검"""
print(notice)

# 이스케이프 문자 (\n 줄바꿈, \t 탭)
message = "설비 점검 안내\n1. 전원 확인\n2. 센서 점검"
print(message)
tab_message = "설비 점검 안내\t1. 전원 확인\t2. 센서 점검"
print(tab_message)

# 문자로 사용할 수 없는 기호도 \를 통해 문자로 사용 가능
sentence = 'I\'m "Toad"'  # I'm "Toad"
print(sentence)
a = "a\\b"  # a\b
print(a)
