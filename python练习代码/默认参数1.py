def my_funtion(a, b=20, c=30):

    return a+b+c

#当只提供一个参数时，b和c为默认值
print(my_funtion(10))
#当提供两个参数时，c为默认值
print(my_funtion(10,100))
#提供三个参数时，全部使用提供的值
print(my_funtion(10,100,1000))




