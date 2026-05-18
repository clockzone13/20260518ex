# """"""
# 1.숫자 5개를 리스트에 저장한 뒤 가장 큰 숫자 출력하기
#  [3, 7, 1, 9, 5]
# """""
# nums = [3, 7, 1, 9, 5]
# maxNum = 0
# for num in nums:
#    if num > maxNum:
#    maxNum = num

# print(f'maxNum: {maxNum}')

# nums = [3, 7, 1, 9, 5]
# nums.sore()
# print(f'{nums[len(nums)-1]}')
# print(f'{nums[-1:][0]}')

# print(max{nums})

# """
# 2. 사용자에게 숫자 입력받아서 1부터 입력한 숫자까지 합계 출력하기 ( 5 )
# """
# userInputNum = int(input('양수 입력하세요.'))
# total = 0
# for num in range(1, userInputNum+1):
#     total += num
# print(f'total: {total}')

# """
# 3. 리스트에 있는 숫자 중 짝수만 출력하기 [1,2,3,4,5,6]
# """
# nums = [1,2,3,4,5,6]
# for num in nums:
#     if num % 2 == 0
#        print(num)

# ""
# 4.리스트 숫자를 오름차순 정렬하기 [5,1,7,3]
# """
# nums.sort()
# print(f'nums: { nums}')         

# nums.sort(reverse=True)
# print(f'nums: {nums}')

# # """"
# # 5. 리스트 숫자를 내림차순 정렬하기 [5,1,7,3]
# # """"
# numbers = [5, 1, 7, 3]

# # 내림차순 정렬
# numbers.sort(reverse=True)

# print(numbers)

# # """
# # 6. 리스트 안 숫자의 평균 구하기 [10,20,30]
# # """
# numbers = [10, 20, 30]

# # 평균 계산
# average = sum(numbers) / len(numbers)

# print(average)

# # """
# # 7. 리스트에서 가장 작은 숫자 찾기
# #  (min() 사용 금지)
# # """
# numbers = [5, 2, 8, 1, 9]

# # 첫 번째 값을 가장 작은 값으로 저장
# smallest = numbers[0]

# # 리스트를 반복하면서 비교
# for num in numbers:
#     if num < smallest:
#         smallest = num

# print("가장 작은 숫자:", smallest)

# # """
# # 8. 1부터 100까지 숫자 중
# # 3의 배수와 5의 배수 출력하기
# # """
# for i in range(1, 101):
#     if i % 3 == 0 or i % 5 == 0:
#         print(i)

# # """"
# # 9. 사용자가 입력한 숫자를 리스트에 저장하다가0 입력하면 종료 후 리스트 출력하기
# # [입력: 3 ,입력: 7, 입력: 2 ,입력: 0] ==> [3, 7, 2,]
# # """ 
# numbers = []

# while True:
#     num = int(input("숫자 입력: "))

#     # 0 입력하면 종료
#     if num == 0:
#         break

#     # 리스트에 저장
#     numbers.append(num)

# print(numbers)

# """
# -PC방 자리 관리 프로그램 

# 너는 PC방 사장이다.
# 손님이 자리에 앉으면 "사용중" 으로 바뀌고, 비어있으면 예약할 수 있다.
# """

#------------------------------------------------------------------------------------------------------

# seats = {
#     1: "빈자리",
#     2: "사용중",
#     3: "빈자리",
#     4: "사용중",
#     5: "빈자리"
# }

# """
# 프로그램 요구사항
# 1.현재 자리 상태를 전부 출력하기
# """
# for num, state in seats.items():
#     print(f"{num}번 자리 : {state}")

# """
# 2. 사용자에게 원하는 자리 번호 입력받기
# """
# print(seats[2])

# """
# 3.예약할 자리 번호 :
# """
# seats[3] = "사용중"

# print(seats)

# """
# 4.빈자리라면 "예약 완료" 출력 해당 자리 상태를 "사용중" 으로 변경 이미 사용중이라면 이미 사용중인 자리입니다 출력
# """
# for num, state in seats.items():
#     if state == "빈자리":
#         print(f"{num}번 좌석 예약 완료")

# """
# 5.예약 후 전체 자리 상태 다시 출력하기
# """

# for num, state in seats.items():
#     print(f"{num}번 자리 : {state}")

# """
# 배달 주문 통계 프로그램 
# 배달 앱에서 하루 주문 데이터를 분석하려고 한다.
# 주어진 주문 목록
# """
# orders = [
#     "치킨",
#     "피자",
#     "치킨",
#     "햄버거",
#     "피자",
#     "치킨"
# ]
# """"
# 프로그램 요구사

# 1. 각 음식이 몇 번 주문됐는지 딕셔너리에 저장하기
# """
# count = {}

# for food in orders:
#     if food in count:
#         count[food] += 1
#     else:
#         count[food] = 1

# print(count)

# """
# 2. 가장 많이 주문된 음식 찾기
# """
# for food in orders:
#     if food in count:
#         count[food] += 1
#     else:
#         count[food] = 1
# max_food = max(count, key=count.get)

# print(f"가장 많이 주문된 음식 : {max_food}")
# print(f"주문 횟수 : {count[max_food]}번")

# """
# 3. 총 주문 개수 출력하기
# """
# print(f"총 주문 개수 : {len(orders)}개")

# """
# 4. 사용자가 음식 이름 입력하면
# 몇 번 주문됐는지 출력하기
# """
# food = input("음식 이름 입력 : ")

# count = orders.count(food)

# print(f"{food} 주문 횟수 : {count}번")

# """
# -시험 결과 분석 프로그램 
# 학원에서 시험 결과를 분석하려고 한다.
# 주어진 데이터
# """
# scores = {
#     "민수": 88,
#     "지훈": 72,
#     "수아": 95,
#     "유진": 64,
#     "서연": 100
# }

# """
# 프로그램 요구사항
# """

# """
# 1.전체 학생 점수 출력하기
# """
# students = {
#      "민수": 85,
#     "영희": 92,
#     "철수": 78,
#     "지은": 95
# }

# # 전체 학생 점수 출력
# for name, score in students.items():
#     print(f"{name} : {score}점")

# """
# 2.평균 점수 계산하기
# """
# total = sum(students.values())
# avg = total / len(students)

# print(f"평균 점수 : {avg}")

# """
# 3.최고 점수 학생 찾기
# """
# top_student = max(students, key=students.get)

# print(f"최고 점수 학생 : {top_student}")
# print(f"점수 : {students[top_student]}점")

# """
# 4.60점 이상은 합격, 미만은 불합격 출력하기
# """
# for name, score in students.items():
#     if score >= 60:
#         print(f"{name} : 합격")
#     else:
#         print(f"{name} : 불합격")

# """
# 5.90점 이상 학생 수 출력하기
# """
# count = 0

# for score in students.values():
#     if score >= 90:
#         count += 1

# print(f"90점 이상 학생 수 : {count}명")

# """
# 6.점수 높은 순으로 학생 출력 도전하기
# """
# # 점수 높은 순으로 정렬
# sorted_students = sorted(students.items(), key=lambda x: x[1], reverse=True)

# # 출력
# for name, score in sorted_students:
#     print(f"{name} : {score}점")