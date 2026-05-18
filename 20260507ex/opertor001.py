
print(10 / 2)
print(3.14 / 0.5)

num1 = 100
num2 = 10
print('num1 / num2= {num1 / num2}')





wigeht = float(input('몸무게(kg):'))
height = float(input('신장(m):'))
bmi = wigeht / (wigeht* height)
print(f'BMI:{bmi: 2f}')



print(0 / 123)


# print(10 / 0)


# 나머지만몫, 거듭제곱

print(10 % 2)
print(10 % 3)

# quiz)홀짝게임
# 주먹 쥔 손을 상대방에게 내밀

inputData = int(input('손 안에 동전 수를 입력하세요.'))
result = inputData % 2
print(result)

#몫(//)
print(10 // 3) # 3
print(6// 2)   # 3




bread = 97
breadCut = 3
mxfrien1 = bread // breadCut
print(f'빵을 나누어 줄 수 있는 학생 수:{mxfrien1}')

restBreadCnt =bread % breadCut
print(f'남은 빵 개수:{restBreadCnt}')
      

print(2**2)
print(2**3)
print(2**10)





man =2 
data = 30 
total = man ** inputData
print(f'{data}일 이후 예상 감염자 수: {total}')