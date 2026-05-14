#定义一个函数，接受一个列表作为参数，并返回一个新的列表，其中每个元素都乘2
def fun(numbers):
    return [x * 2 for x in numbers]

a = [1,2,3,4]
print(fun(a))
    
