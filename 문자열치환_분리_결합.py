alphabet = "a,b,c,d"
print(alphabet.split(',',1))

fruit = "사과, 배, 감, 바나나"
fruit_basket = fruit.split(', ')
joined_basket = "/".join(fruit_basket)
print("다시 붙은 과일바구니", joined_basket)

# 실습5
date = ['2025','01','15']
joined_date = "-".join(date)
print(joined_date)

# 실습6
print(2025,1,15)
print(2025,1,15,sep='-')

splited = fruit.split(', ')
joined = '/'.join(splited)
print(splited)
print(joined)   # 결과는 replace(",",'/')와 동일

# 실습7
dated = '2025/01/15'
split_dated = dated.split('/')
joined_dated = '-'.join(split_dated)
replaced_dated = dated.replace("/","-")
print(split_dated)
print(joined_dated)
print(replaced_dated)

# 실습8
status = '1,NORMAL,25.3'
sp_status = status.split(",")
st_status = sp_status[1].strip()
lo_status = st_status.lower()
print(lo_status)
print(sp_status[1].strip().lower())  # 이게 더 좋은 버전


