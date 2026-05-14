def add_end(L=None):   #None是不变对象
    if L is None:
        L = []
    L.append('END')
    return L
print(add_end())
