#定义一个包含必选参数、默认参数、可变参数和关键字参数的函数plus()
def plus(x, y, z=0, *args, **kw):
    print("x=", x)
    print("y=", y)
    print("z=", z)
    print("args=", args)  #可变未知参数
    print("kw=", kw)        #关键字参数
#调用plus函数， 输入两个参数1、2
plus(1,2)
