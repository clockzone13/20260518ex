# 비교 연산자 
...
a == b a와 b느 같다. => true or False
a != b a와 b는 같지 않다 => true of False
a > b  
a >= b
a < b 
a >= b
...

num1 = 10; num2 = 20

print(num1 == num2)
print(num1 != num2)
print(num1 >= num2)
print(num1 < num2)
print(num1 <= num2)



....



...
heinght = int(input('어린이의 신장을 입력하세요.'))
print(heinght >= 120)

#문자 vs 문자 비교 => 아스키 코드
print('a' == 'b')  #False 97 == 98
print('a' < 'b')   #True  97 < 98
print('a' < 'b')   #False 97 > 98

# 문자열 비교
str1 = 'hello'
str2 = 'hello'
print(str1 == str2)  # True
print(str1 != str2)  # False 
print('.....................')
print(str1 > str2)   # False
print(str1 < str2)   # False
print('......................')

 str1 = 'hello'
 str2 = 'hello'
 print(str1 == str2)  #False
 print(str1 != str2)  #False

str1 = 'Hello'
str2 = 'python'
print(f'str1 != str2 :{str1 != str2}')
