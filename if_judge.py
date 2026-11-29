# age = 21
# if age < 18:
#     print("juvenile")

# score = input("please input your score: ")
# if score == '100':
#     print("Awesome!")

# if score == '60':
#     print("Work harder!")

# 注意 input 返回的结果默认为字符串类型，而判断条件中的100和60为整数类型，故必须加上双引号使其变成字符串类型才能正确进行判断

# 比较运算符 comparison operator
# == 判等
# != 不等
a = 666
b = 999
print(a == b)
if a < b:
    print('a is smaller than b')

# logical operator
# and
c = 999
if a != c and b == c:
    print("yes")

# or
# not
print(not 3 > 9)

# 三目运算符 ternary operator
# basic structure: 为真结果 if 判断条件 else 为假结果
print("yes") if 3 > 1 else print("no")

# if-else
if a == 666:
    print("Wow")
else:
    print("Oh")

# if-elif-else
score = 96
if 96 <= score <= 100:  # python 中可以写这样的连等
    print("A+")
elif 93 <= score <= 96: # score == 96 的条件与前一个有重复，只会执行第一个符合条件的
    print("A")