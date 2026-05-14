user_email = 'simgfhoyg@itcast.cn'
#判断user_email 是否有多个@
at_count = user_email.count('@')
if at_count > 1:
    print('邮箱地址不合法，出现了多个@符号!')
else:
    #根据@将字符串截取为多个部分
    result =  user_email.split('@')
    #输出用户名和邮箱后缀
    print(result[0], result[1])
