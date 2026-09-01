# 员工管理系统

menu = '''
----- 功能菜单 -----
      1.用户注册
      2.用户登录
      3.添加用户
      4.查看所有用户
      5.查看指定用户
      6.删除指定用户
      7.删除所有用户
      8.修改指定用户信息
      9.退出
'''

user_info = {
    "dream": {
        "id": 1,
        "username": "dream",
        "password": "123",
        "role": "admin",
        "age": 18,
        "gender": "male",
        "hobby": ["music", "run"]
    }
}

login_dict = {
    "username": None,
    "roel": None
}

while True:
    print(menu)
    func_id = input("请输入功能ID：")
    if not func_id.isdigit():
        print("输入的功能ID不合法！")
        continue
    func_id = int(func_id)
    if func_id not in list(range(0, 10)):
        print("当前功能ID不存在！")
        continue
    elif func_id == 1:
        print("欢迎来到注册功能！")
        username = input("请输入用户名：")
        password = input("请输入密码：")
        if username in user_info:
            print("当前用户名已存在，请登录")
            continue

        if (username == "dream") and (password == "123"):
            role = "admin"
        else:
            role = "user"
        user_info[username] = {
            "dream": {
                "id": None,
                "username": username,
                "password": password,
                "role": role,
                "age": None,
                "gender": None,
                "hobby": []
            }
        }
        print(f"当前用户 {username} 注册成功！")
    elif func_id == 2:
        print("欢迎来到登录功能！")
        username = input("请输入用户名：")
        password = input("请输入密码：")
        user_detail = user_info[username]
        if not user_detail:
            print("当前用户不存在，请先注册！")
            continue
        if password != user_detail.get("password"):
            print("密码错误！")
            continue
        login_dict["username"] = username
        login_dict["role"] = user_detail.get("role")
        if user_detail.get("role") == "admin":
            role = "管理员"
        else:
            role = "用户"
        print(f"欢迎 {role}  {username} 登录成功！")
    elif func_id == 3:
        print("欢迎来到添加用户功能！")
        print(login_dict)
        if login_dict.get("role") != "admin":
            print("不是管理员，没有全权限！")
            continue
        while True:
            username = input("请输入用户名：").strip()
            password = input("请输入密码：").strip()
            role = input("请输入角色：").strip()
            age = input("请输入年龄：").strip()
            if not age.isdigit():
                print("当前年龄不合法！")
            age = int(age)
            if age < 0 or age > 120:
                print("年龄非法！")

            user_id = input("请输入用户的ID：").strip()
            gender = input("请输入用户的性别(0/1)：").strip()
            if gender == "0":
                gender = "male"
            elif gender == "1":
                gender = "female"
            else:
                continue
            hobby_list = []
            while True:
                hobby = input("请输入爱好，输入 q 退出")
                if hobby == "q":
                    break
                else:
                    if hobby in hobby_list:
                        print("当前爱好已存在！")
                        continue
                    else:
                        hobby_list.append(hobby)
            user_info[username] = {
                "username": {
                    "id": user_id,
                    "username": username,
                    "password": password,
                    "role": role,
                    "age": age,
                    "gender": age,
                    "hobby": hobby_list
                }
            }
            continue_choice = input("是否继续添加员工信息（Y/N）：")
            if continue_choice == "Y":
                continue
            else:
                break
    elif func_id == 4:
        print("欢迎来到查看所有用户功能！")
        print(user_info)
    elif func_id == 5:
        print("欢迎来到查看指定用户功能！")
    elif func_id == 6:
        print("欢迎来到删除指定用户功能！")
    elif func_id == 7:
        print("欢迎来到删除所有用户功能！")
    elif func_id == 8:
        print("欢迎来到修改指定用户功能！")
    else:
        print("欢迎下次再来！")
        break
