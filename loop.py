# while loop
i = 1
while i <= 10:
    print("hello")
    i += 1

# 计算1+2+...+100=
i = 1
sum = 0
while i <= 100:
    sum += i
    i += 1
print(sum)

# for loop
# basic structure
'''
for 临时变量 in 可迭代对象:
    循环体
'''
str = 'hellopython'     # 字符串是可迭代对象
for i in str:
    print(i)
# 临时变量可以任写，i、j、k...皆可

# range()
for i in range(1, 6):       # 左闭右开
    print(i)
for i in range(5):          # 默认从 0 开始，循环 5 次
    print(i)

sum1 = 0
for i in range(1, 101):
    sum1 += i
print(sum1)

# break 和 continue
for i in range(5):
    if i == 3:
        print("skip")
        continue;
    print(i)

j = 0
while j < 5:
    if j == 3:
        print("skip")
        j += 1          # while 循环中不会自动更新循环变量，因此在 continue 前一定要更新循环变量，否则会陷入死循环
        continue
    print(j)
    j += 1