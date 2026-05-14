#用户输入年份，打印出对应的生肖

num = int(input("请输入年份："))

if (num - 2020) % 12 == 0:
    print("鼠")
elif (num - 2021) % 12 == 0:
    print("牛")
elif (num - 2022) % 12 == 0:
    print("虎")
elif (num - 2023) % 12 == 0:
    print("兔")
elif (num - 2024) % 12 == 0:
    print("龙")
elif (num - 2025) % 12 == 0:
    print("蛇")
elif (num - 2026) % 12 == 0:
    print("马")
elif (num - 2027) % 12 == 0:
    print("羊")
elif (num - 2028) % 12 == 0:
    print("猴")
elif (num - 2029) % 12 == 0:
    print("鸡")
elif (num - 2030) % 12 == 0:
    print("狗")
else:
    print("猪")
