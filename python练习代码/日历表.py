import calendar

year = int(input("请输入年份："))
month = int(input("请输入月份:"))

a = calendar.month(year, month)
print(a)
