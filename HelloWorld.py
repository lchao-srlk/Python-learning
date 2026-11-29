# python 是面向对象的解释型高级编程语言，是强类型的动态脚本语言

print("Hello, world!")
print(345)
print("345")
print("345")
print("345")
print("345")
print("hahaha""heiheihei""xixixi")
print("hahaha","heiheihei","xixixi")
print("hahaha","heiheihei","xixixi",sep=',',end="1")
# end 的默认值是'\n'，换用1后后续一个输出不会换行

num = 1
num1 = 2
print(num1)
print("num")
print(num)
# 变量只有在被赋值后才会被创建

a = 666
b = a
c = "abc"
print(a)
print(b)
print(c)
a = 999
print(a)
print(b)
# b 的值不会被改变

# 标识符只能以字母、下划线、数字组成，python3中允许使用中文作为标识符，但是不推荐
# 数字不能放在标识符开头
# 标识符被包含在括号内不会对标识符本身产生影响
(price) = 1
print(price)
# 标识符不能使用关键字
# 严格区分大小写

# 数值类型
# 使用 type() 函数检测数值类型
# 1.整型int
num = -5
print(type(num))
# 2.浮点型float
# 3.bool类型
# 固定写法：True为真，False为假，true/false是错误的
print(type(True))
print(True + 1)
# bool 可以当作整型处理

# 4.复数complex
# 固定写法：z = a + bj，虚数单位只能是j
z = 2+3j
print(type(z))
print(z)

# 字符串类型 str
# 需要加上引号，单引号、双引号都行，包含了多行内容时也可以使用三引号
print('lch')
print('''lch''')
print("lch")
print('''哈哈
嘻嘻
''')

'''
这是多行注释，不是字符串
'''

longStr = '''multi
line
str'''
print(longStr)

# 格式化输出
# 占位符：生成一定格式的字符串
# %
# %s 字符串
name = "lch"
print("my name is %s" % name)
# %d 整数
age = 18
print("my name is %s, my age is %d" %(name, age))
# %nd 显示为n字符宽度的整数
# %0nd 显示为n字符宽度的整数，左侧不足位数用0不全
print("%05d" % age)
# %f 浮点数
fnum = 1.12345678
print("%f" %fnum)
# 默认保留到小数点后第六位，遵循四舍五入
# %.nf 浮点数，n 设置保留到小数点后第 n 位，遵循四舍五入
print("%.4f" % fnum)
# %%
print("%")
print("11%%")
print("11%%" %()) # 只输出一个 %

# f 格式化
# 格式：f"...{表达式}..."，输出时会讲表达式的值带入
print(f"my name is {name}, I am {age} years old")

# 算数运算符
# + - * / // % **
# / 的结果类型一定是 float
print(type(1/1))
# // 为整除，取商的整数部分（向下取整，非四舍五入），结果类型为 int
a = 5
b = 2
print(a//b)
print(type(a//b))
print(type(1//1))
print(type(1.0//1)) # + - * // 对于算数运算符，只要有一个运算数为 float，则结果为 float
# % 取余
print(a%b) # 5/2 = 2...1
print(type(a%b))
print(type(int))
print(type("int"))
print(type(type))
print(type(print))
print(type(type(print)))
# ** 幂运算，m**n 表示 m 的 n 次方
# 幂运算具有最高优先级，使用()可以改变有限集

# = 复制运算符
# +=
# a += 1 等价于 a = a + 1
# -=
n = 10
n += n
print(n)
# print(10 += 1)，赋值运算符只能对变量赋值，左边必须为变量，右边可以是变量也可以是常量

# input(prompt)
name = input("please input your name: ")
print(name)

# 转义字符
# \t 制表符，通常表示四个空格，也称缩进
print("hello\tworld")

# \n 换行符
# \r 回车，表示将当前位置移到本行开头
print("hello\rworld")   # 输出中只能看到 world
print("hellooo\rworld") # 输出中在 world 后会有 oo

# \\ 反斜杠符号
print("hello\world")
print("hello\\world")
# 以上两种输出是一样的
print("hello\torld")
print("hello\\torld")

# 取消转义
# python r 原生字符串取消引号内部转义
print(r'lch\t18\\')