#输入两个数值并设计一个函数， 比较它们的大小关系并输出
num1=int(input("输入第一个数："))
num2=int(input("输入第二个数："))
def compare_number(a,b):
#定义函数并设置传入函数
    if a>b:
        print("{0}>{1}".format(a,b))
    elif a==b:
        print("{0}={1}".format(a,b))
    else:
        print("{0}<{1}".format(a,b))
compare_number(num1,num2)   #调用函数并传递函数
