def my_funtion(a, b=20, c=30):
    return a+b+c


print(my_funtion(10))
print(my_funtion(10, 100))
print(my_funtion(10, 100, 1000))
#带有默认值的参数一定要位于参数列表的最后面
