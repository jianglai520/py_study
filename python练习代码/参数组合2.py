#定义一个包含必选参数、默认参数、可变参数、关键字参数的函数plus()
def plus(x, y, z=0, *args, **kwargs):
    print('x=',x)
    print('y=',y)
    print('z=',z)
    print('args=',args)
    print('kwargs=',kwargs)
#调用函数plus(), 输入参数x=1,y=2,z=3,args=(4,5,6),kwargs={}
plus(1,2,3,*(4,5,6))
print('\n')
#调用函数plus(), 输入参数x=1,y=2,z=3,args=(4,5,6),kwargs={'k':7,'m':8}
plus(1,2,3,4,5,6,k=7,m=8)
