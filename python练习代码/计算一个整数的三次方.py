#在控制台输入一个整数， 并求它的三次方，ok?come on.
n=int(input("输入一个整数n:"))
#定义函数
def number_power(n):
    return n ** 3
result=number_power(n)  #调用并传递参数
print(result)  #输出
