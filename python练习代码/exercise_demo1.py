#编写一个提示输入年、月、日的信息
year=int(input("请输入年份："))
month=int(input("请输入月份:"))
day=int(input("请输入日期："))

if month*day==year:
    print("这是神奇的一天")
else:
    print("这是不那么神奇的一天，请你好好生活哦")
