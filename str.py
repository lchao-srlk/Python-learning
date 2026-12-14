# 字符串编码是二级制数据与语言文字的一一对应关系
# Unicode：所有字符都是 2 个字节
# 优点：字符与数字之间转换速度更快
# 缺点：占用空间大

# UTF-8码：精准，对不同的字符用不同长度的字节数，比如常用英文字母用 1 字节，中文用 3 字节，特别生僻的用 6 字节
# 优点：节省空间
# 缺点：字符与数字的转换速度较慢

# 字符串编码
a = 'hello'
print(a, type(a))       # a 为字符串类型，字符串以字符为单位进行处理
a1 = a.encode()         # 编码
print("编码后：", a1)   # 编码后为 b'hello' 
print(type(a1))         # 编码后类型为 bytes，以字节为单位进行处理
a2 = a1.decode()        # 解码
print(a2, type(a2))     # a2 与 a 内容和类型均相同
a3 = a.encode("utf-8")  # encode() 和 decode() 函数可以有参数
print(a3, type(a3))
b = "你好"
b1 = b.encode("utf-8")
print(b1, type(b1))
b2 = b1.decode("utf-8")
print(b2, type(b2))

# 字符串常见操作
# + 字符串拼接
print('10' + '10')
name1 = "你"
name2 = "好"
print(name1, name2)             # 默认以 SPACE 为间隔
print(name1 + name2)
print(name1, name2, sep='')

# * 重复输出
print("好好学习"*5, sep='\n')   # 此处 sep 不体现作用，可以直接将要用来间隔的字符写在字符串里面
print("好好学习\t"*5)

# 成员运算符
# 作用：检测字符串中是否包含了某子字符串
# in
# not in
name = "hello"
print('h' in name)
print('a' in name)
print('h' not in name)
print('a' not in name)
print('hel' in name)
print('helo' in name)

name3 = "你好"
print('a' in name3)
print("你" in name3)

# 下标
# 从左往右，下标从 0 开始
# 格式：字符串名[下标值]
name = "helloworld"
print(name[0])
# print(name[10])   # 下标超出范围报错
# 从右往左，下标从 -1 开始
print(name[-1])
print(name[-9])
print(name[-10])

# 切片
# 语法：[开始位置: 结束位置: 步长]
# 包前不包后，从起始位置开始，到结束位置的前一位结束（不包含结束位置）
print(name[0:4])
print(name[5:7])
print(name[:])
print(name[3:])
print(name[:5])
# 从右往左
print(name[:-1])
print(name[-1:])
print(name[-1:-5])
# 步长的绝对值表示切取间隔，正负号决定切取方向，正数表示从左往右，负数表示从右往左
print(name[-1::-1])
print(name[-1:-5:])       # 如果不写步长，默认为 1，从左往右切，对于此语句，切取方向与开始到结尾方向不一致，切取结果为空
print(name[0:-2:2])

# 查找
# find(子字符串, 开始位置下标, 结束位置下标)    # 同样左闭右开
# 返回子字符串在母字符串中开始位置的下标，未找到则返回 -1
# 开始和结束位置下标可以省略，表示在整个字符串中查找
name = 'helloworld'
print(name.find("hello"))
print(name.find('l'))
print(name.find('a'))
print(name.find('l',3))

# index 其余与 find 相同，只是找不到时报错，而非返回 -1

# count 返回某个子字符串在母字符串中出现的次数，没有则返回 0

# 判断
# startswith 是否以某个子字符串开头，返回 True/False
print(name.startswith('hel'))
print(name.startswith('ello', 1, -1))
print(name.startswith('hallo'))

# endswith

# isupper() 检测字符串中是否所有字符均为大写
print('SEU'.isupper())
print('SEU'.islower())

# 修改
# replace() 替换
# str_name.replace(旧内容, 新内容, 替换次数)
# 替换次数可以省略，默认全部替换
name = 'helloworld'
str1 = name.replace('e', 'a')      # 不会修改 name
print(name)
str2 = name.replace('l', 's', 2)
print(name)
print(str1)
print(str2)

# split() 从指定字符位置切分字符串，指定字符在输出中会被删除，以列表形式返回分割出的字符串
# 若母字符串中不包含指定的分割字符，则不分割
print(name.split('o'))
print(name)
print(name.split('o', 1))       # 指定只分割一次

# capitalize() 第一个字符大写，只第一个字符大写，原来要是有其他大写也都会变成小写
print(name.capitalize())
st = "hellOWorLd"
print(st.capitalize())

# lower() 大写字母转小写
# upper() 小写字母转大写