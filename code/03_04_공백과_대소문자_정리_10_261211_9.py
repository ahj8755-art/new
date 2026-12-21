# 대소문자 조작
status = "Normal"
uppered_status = status.upper()  # NORMAL
print("원본:", status)
print("upper:", uppered_status, uppered_status.isupper())
lowered_status = status.lower()  # normal
print("lower:", lowered_status, lowered_status.islower())

sentence = "this Apple is delicious."
capitalized_sentence = sentence.capitalize()  # This apple is delicious.
print("capitalize:", capitalized_sentence)
titled_sentence = sentence.title()  # This Apple Is Delicious.
print("title:", titled_sentence)

# 문자열 공백 처리
status = "    정  상     "
print("원본:", status)
print("strip:", status.strip())  # 정  상
print("lstrip:", status.lstrip())  # 정  상-공백-
print("rstrip:", status.rstrip())  # -공백-정  상

status_2 = "====정=상===="
print("원본:", status_2)
print("strip:", status_2.strip("="))  # 정=상

# 메서드 체이닝
status = "   NorMal   "
stripped_status = status.strip()
lowered_status = stripped_status.lower()
print("체이닝 미적용:", lowered_status)

trimmed_status = status.strip().lower()
print("체이닝 적용:", trimmed_status)
