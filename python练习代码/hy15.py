#当非零整数a除另一个整数b，余数为0时，a称为b的因子。如果不是为零，则a不是b的因子
#定义函数
def fun():
    if a % b == 0:
        print("a是b的因子")
    else:
        print("a不是b的因子")
#控制台输入值
a = int(input("输入一个大于零的整数："))
b = int(input("输入一个大于零的整数："))
#调用
fun()
