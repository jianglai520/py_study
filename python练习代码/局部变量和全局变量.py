#定义全局变量
g_val = 100


#在函数内部可以访问全局变量
def my_funtion1():
    print(g_val)
#在函数内部定义局部变量 my_val
def my_funtion2():
    global my_val   #声明使用全局变量my_val
    my_val = 100


#尝试输出my_funtion2 函数中定义的局部变量
def my_funtion3():
    print(my_val)


#函数调用
my_funtion1()
my_funtion2()
my_funtion3()
