#输入两个数值并设计一个函数， 比较它们的的大小关系并输出
num1=int(input("输入第一个数："))    #int()表示整形, 如果输入的数字并非整数会报错
num2=int(input("输入第二个数："))  #若输入非整数，程序会报错
def compare_number(a,b):    
#定义函数并设置传入参数
    if a > b:
        print("{0}>{1}".format(a,b))   #字符串格式化
    elif a == b:
        print("{0}={1}".foramt(a,b))
    else:
        print("{0}<{1}".format(a,b))
compare_number(num1,num2)   #调用函数并传递参数
