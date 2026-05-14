def add_end(L=[]):  #默认参数必须指向不变对象
    L.append('END')
    return L
print([1,2,3])
print('END')
print(add_end([1,2,3]))
print(add_end(['x', 'y', 'z']))
print(add_end())
