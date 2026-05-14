#定义一个plus函数， 有三个参数， 返回值是三个参数之和
def plus(x, y, z):
    return x+y+z
#有个dict列表， 其中三个键的值分别为1、2、3
dict={'x':1, 'y':2, 'z':3}
#将dict列表中的三个值传入plus()函数中， 得到返回值d
d=plus(dict['x'], dict['y'], dict['z'])
#输出d
print(d)
