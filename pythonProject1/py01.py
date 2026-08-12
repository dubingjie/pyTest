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









