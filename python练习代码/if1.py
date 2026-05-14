#输入您的姓名
username = input("请输入您的名字：")
#输入密码
password = input("请输入密码：")

#判断密码是否正确
if username == 'admin' and password == 'admin':
    #打印欢迎信息
    print('欢迎 %s 登录系统！' % username)
else:
    print('用户名或者密码不正确')
