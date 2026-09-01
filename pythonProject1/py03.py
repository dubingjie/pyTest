# 列表生成式
"""
name_list = ["dream", "opp", "hope"]
age_list = [18, 19, 20]
names_list = []
for i in name_list:
    names_list.append(i.upper())
print(names_list)
# 列表生成式
print([i.upper() for i in name_list])
"""

# 字典推导式

# 【一】登录注册
# 多用户的登录注册

# 我的作业答案如下：

menu = '''
-----多用户登录注册-----
     1.登录
     2.注册
     3.退出
'''
print(menu)

data_info = {
    "dream": {"username": "dream", "password": "1"},
    "opp": {"username": "opp", "password": "2"},
    "hope": {"username": "hope", "password": "3"}
}

while True:
    try:
        option = int(input("请输入菜单选项：").strip())
        if option == 1:
            input_name = input("请输入用户名：").strip()
            if input_name not in data_info:
                print("用户不存在！请先注册")
                continue
            input_password = input("请输入密码：").strip()
            if input_password == data_info[input_name]["password"]:
                print("登录成功")
                continue
            else:
                print("密码错误！")
                continue
        elif option == 2:
            input_name = input("请输入用户名：").strip()
            if input_name == "":
                print("用户名不能为空！")
                continue
            if input_name in data_info:
                print("用户名已经存在")
                continue
            input_password = input("请输入密码：").strip()
            if input_password == "":
                print("密码不能为空！")
                continue
            data_info[input_name] = {"username": input_name, "password": input_password}
            print("注册成功")
            continue
        elif option == 3:
            print("已退出")
            break
        else:
            print("请输入有效菜单号！")
            continue
    except ValueError as e:
        print("请输入有效菜单号！")
        continue
