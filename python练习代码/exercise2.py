#用户输入其想购买的数量，显示折扣的金额（如果有的话）和打折后的总价款
number=int(input("请输入您想要购买的数量:"))
if number < 10:
    price = number * 99
elif number <= 19:
    price = number * 99 * 0.9
elif number <= 49:
    price = number * 99 * 0.8
elif number <= 99:
    price = number * 99 * 0.7
else:
    price = numbet * 99 * 0.6
print("打折的金额为：",number*99-price)
print("打折后的总价格为：",price)
