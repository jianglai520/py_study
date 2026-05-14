#获取用户注册用户名
register_username = input('请输入您的姓名：')
#去除用户两侧的空格
register_username = register_username.strip()
#判断字符串是否全部为字母
if register_username.isalpha():
    print('恭喜你:', register_username,'注册成功')
else:
    print('注册失败')
