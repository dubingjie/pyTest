# 登录注册
# 多用户登录注册
menu = '''
----- 菜单 -----
    1.注册
    2.登录
    3.退出
----- 菜单 -----
'''
user_data = {}

while True:
    print(menu)
    func_id = input("请输入功能ID：").strip()
    if not func_id.isdigit():
        print("功能ID非法！")
        continue
    func_id = int(func_id)
    if func_id not in [1, 2, 3]:
        print("当前功能ID不存在！")
        continue
    if func_id == 1:
        print("欢迎来到注册功能！")
        username = input("请输入用户名：").strip()
        if username == "":
            print("用户名不能为空！")
            continue
        if user_data.get(username):
            print(f"当前{username}用户已经存在，请登录！")
            continue
        password = input("请输入密码：").strip()
        if password == "":
            print("密码不能为空！")
            continue
        if len(password) != 3:
            print("密码必须是3位！")
            continue
        num_list = []
        for i in range(0, 10):
            num_list.append(str(i))
        _data = {}
        for i in password:
            if i in num_list:
                _data[i] = 1
        if len(_data) == 0:
            print("密码必须包含数字！")
            continue
        user_data[username] = {
            "username": username,
            "password": password
        }
        print(f"当前用户{username}注册成功！")
        continue
    elif func_id == 2:
        print("欢迎来到登录功能！")
        username = input("请输入用户名：").strip()
        password = input("请输入密码：").strip()
        if username not in user_data:
            print("当前用户不存在，请先注册！")
            continue
        if user_data[username]["password"] != password:
            print("密码错误！")
            continue
        else:
            print("登录成功！")
    else:
        print("退出成功！")
        break
