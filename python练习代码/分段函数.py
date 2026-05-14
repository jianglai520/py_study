#用户输入x的值，按分段函数形式计算y的值，结果保留到小数点后四位
import math

x = int(input("请输入x的值："))

if x < 0:
    print(f"y的值为：{(x ** 2 + 5):.4f}")
elif 0 <= x < 10:
    print(f"y的值为：{(math.sin(math.radians(x))):.4f}")
else:
    print(f"y的值为：{(math.exp(x) - math.log(x)):.4f}")
