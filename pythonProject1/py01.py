userName = "dream"
print(type(userName))
print(id(userName))
num1 = 123
print(type(num1))
NUM = 456
print(type(NUM))
print(1 + 1)
print(2 > 1)
s1 = 'aaa'
s2 = "bbb"
s3 = """ccc"""
s4 = '''ddd'''
print(s1)
print(s2)
print(s3)
print(s4)
print(s1, s2, s3, s4)
# 可以放多行字符
print('''
111
222
333
''')
print("dream"[0])
print("dream"[-1])
sentence = "hello %s hello %s hello"
print(sentence % (1, 2))
sentence2 = "aa{}bb{}cc"
print(sentence2.format(1, 2))
sentence3 = "aaa{name}bbb{age}ccc"
print(sentence3.format(name="111", age=20))
print(sentence3.format(age=22, name="222"))

sentence1 = "my name is {}, my age is {}"
print(sentence1.format("dream", "18"))

name = "jack"
age = 20
sentence4 = f"{name} is {age} "
print(sentence4)
names = ["aa", "bb"]
print(names)
print(names[0])

data_info = ["aaa", "bbb", "ccc", [18, 19, 20, ["d", "e", "f"]]]
print(data_info)
print(data_info[3][3][0])

person_info = {
    "name": "jack",
    "age": 20,
    "gender": "male"
}
print(person_info["name"])
print(person_info["age"])
print(person_info.get("name"))

# 用字典["key"]的方式会报错
# print(person_info["hobby"])
print(person_info.get("hobby"))   # 输出None

info = {
    "name": "jack",
    "address": {
        "country": "china",
        "info": [111, 222, {"编号": "888", "hobby": ["music", "run", "draw"]}]
    }
}
print(info["name"])
print(info["address"])
print(info["address"]["country"])
print(info["address"]["info"][0])
print(info["address"]["info"][2])
print(info["address"]["info"][2]["hobby"][0])

print(f"my name is {info["name"]} and my county is {info["address"]["country"]}")


# 元组类型
t1 = (1, 2, 3)        # 标准写法
t2 = 1, 2, 3          # 括号可以省略
t3 = ("a", 18, [1, 2])   # 和列表一样，可以混装类型
t4 = ()      # 空元组
t5 = (5, )   # 单元素元组，逗号必须加！！
t6 = (5)     # 这不是元组，是数字5
print(t1)
print(t2)
print(t3)
print(t4)
print(t5)
print(t6, type(t6))
print(t1[1])
print(t3[2][1])  # 2
print(t1[-1])    # 3
print(t1[0:2])   # 从第0个开始往后数两个
print(len(t1))   # t1的长度：3
print(18 in t1)  # 返回False，判断元组里面有没有18

# 字符串后面加逗号，就会变成元组类型（整型一样），就=name2 = ("dream", )
name1 = "dream",
print(name1, type(name1))
name2 = ("dream", )
print(name2, type(name2))
name3 = ("dream")   # 字符串类型
print(name3, type(name3))

# 还有一种用法：
name4, age = ("dream", 18)
print(name4, age)

# 集合类型：无序、不重复
# 数字乱序但不变，字符串乱序还会变
num_set = {1, 2, 3, 1, 1, 1, 1}
print(num_set, type(num_set))
# 向集合中追加元素
name_set = {"dream", "bbb", "ccc"}
name_set.add("ddd")
print(name_set)

# 删除指定的元素
name_set.remove("ccc")
print(name_set)

# 集合的运算：并叫=交差补
set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}
print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))

# 用户与程序交互
# 通过 input 获取到的结果是 str 类型
# userName = input("请输入用户名：")
# password = input("请输入密码：")
# print("userName:", userName)
# print("password:", password)
# 字符串相加是拼接作用
# print(userName + password)
# 如果想要相加，需要强制类型转换
# 只能转换符合整数类型的字符串
# print(int(userName) + int(password))


# print() 的用法
print("aaa")
b = "bbb"
print(b)
# 有一个默认的参数：end = "\n" 表示换行
print("dr\neam")   # 会被分开
print("dream", end="*")   # 以 * 为分隔
print("dream")            # 输出dream*dream


# 算数运算符
n1 = 10
n2 = 3
print(n1 % n2)   # 取余，余数
print(n1 // n2)  # 取模，商
print(n1 ** n2)  # 幂次方

# 比较运算符，得到 bool 类型的值
print(n1 > n2)
print(n1 < n2)
print(n1 == n2)
print(n1 != n2)
print(n1 >= n2)
print(n1 <= n2)

# 赋值运算符 =  +=  -=  *=  /=  //=
n1 += n2
print(n1)  # 13
n1 -= n2
print(n1)  # 10
n1 *= n2
print(n1)  # 30
n1 /= n2
print(n1)  # 10.0

# 链式赋值
# a = b = c = d = 10   # 都是10

# 交叉赋值
n1 = 10
n2 = 3
print(n1)
print(n2)
n1, n2 = n2, n1
print(n1)
print(n2)

# 解压赋值
# 可以将列表、元组、集合、能够索引取值的类型中的每一个元素按照位置获取
num_list = [1, 2, 3]
a, b, c = num_list
# 等价于a, b, c = [1, 2, 3]
print(a)
print(b)
print(c)
# 列表中的元素少于/多于前面的变量个数，就会报错
# a, b, c, d = num_list
# print(d)

# 可以用 _ 来表示不需要的变量值
a, b, _ = num_list
print(a)
print(b)

# 逻辑运算符  and  or  not
a = 10
b = -10
print(a > 0 and b < 0)
print(a > 0 and b > 0)
print(a > 0 or b > 0)
print(not a < 0)

# 成员运算，判断某个成员在某个成员里面  in / not in
num_list = [1, 2, 3]
print(1 in num_list)
print(6 in num_list)
print(7 not in num_list)

# 身份运算  判断这个值是否是另一个值
a = 1
b = "1"
print(a is b)
print(a is not b)

# == 和 is 的区别
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)
print(a is b)
print(a is c)

# 单分支结构
score = 90
if score >= 90:
    print("优秀")

# 双分支结构
score = 56
if score >= 60:
    print("及格")
else:
    print("不及格")

# 多分支结构
score = 78
if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 70:
    print("一般")
elif score >= 60:
    print("及格")
else:
    print("不及格")

# 登录注册练习
# username1 = "123456"
# password1 = "123456"
# username2 = input("请输入用户名：")
# password2 = input("请输入密码：")
# if username1 == username2 and password1 == password2:
#     print("登录成功")
# elif username1 != username2 and password1 ==password2:
#     print("用户名错误")
# elif username1 == username2 and password1 != password2:
#     print("密码错误")
# else:
#     print("用户名和密码都错误")

# while循环
count = 0
while count < 5:
    print(count)
    count += 1
