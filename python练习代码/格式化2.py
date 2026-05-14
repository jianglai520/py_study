#定义字符串变量name
name = '小明'
format_string1 = '我的名字是%s, 请多多关照！'%name
print(format_string1)
#定义字符串变量student_no
student_no = '0000001'
format_string2 = '我的学号是%s'%student_no
print(format_string2)
#定义小数
price = 9.00
weight = 5.00
money = 45.00
format_string = '苹果单价为%.02f元/斤，购买%.02f斤，需要支付%.02f元'%(price, weight, money)
print(format_string)
