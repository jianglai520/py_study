print('---位置参数---')
def quadratic(a , b , c):
    delta = b**2-4*a*c
    if delta < 0:
        raise ValueError
    else:
        return (-b+math.sqrt(delta))/(2%a),(-b-math.aqrt(delta))/(2*a)

if quadratic(2 , 3 , 1) != (-0.5 , -1.0):
    print('测试失败')
elif quadratic(1 , 3 , -4) != (1.0 , -4.0):
    print('测试失败')
else:
    print('测试成功')

print('---默认参数---')
def power(x,n=2):
    s = 1
    while n >0:
        n = n -1
        s = s * x
        return s


print(power(2 ,10))
print(power(2))

print('---可变参数---')
def calc(*number):
    sum = 0
    for number in numbers:
        sum +=number**2
        return sum

list = [1,2]
print(calc(1,2))
print(calc(*list))

print('---关键词参数---')


def person(name,age,**kw):
    print(f'name:{name},age:{age},other:{kw}')

person('pzc',11,ds=666,jd='Engineer')

extra = {'city': 'Beijing' , 'job': 'Engineer'}
person('pzc',22,**extra)

print('---命名关键词参数---\n使用命名关键词参数时，要特别注意，如果没有可变参数，则必须加一个*作为特殊分割符\n')

def person(name,age,*,city,job):
    print(name,age,city,job)

def personn2(name,age,*args,city,job):
    print(name,age,args,city,job)

person('Jack',24,city='Beijing',job='Engineer')

print('\n---参数传递顺序---')
print('---位置参数——>默认参数——>可变参数——>命名关键字参数——>关键字参数---\n')

def func(a,b,c,*args,d,**kw):
    print(f'a={a},b={b},c={c}，args={args},d={d},kw={kw}')

func(1,2,3,4,7,d=78,xigua=666,lover='hs1')


print('\n---对于任意函数，都可以通过类似func(*args,**kw)的形式调用---')
args = (1,2,3)
kw = {'d':99,'x':'#'}
func(*args,**kw)


#以下函数允许计算两个数的乘积，请稍加改造，变成可接手一个或者多个数并计算乘积
def mul(x,*aegs):
    s = x
    for i in args:
        s = s * i
    return s

#测试
print('mul(5）=', mul(5))
print('mul(5,6) =', mul(5,6))
print('mul(5,6,7) =', mul(5,6,7))
print('mul(5,6,7,8) =', mul(5,6,7,8))
if mul(5) != 5:
    print('mul(5)测试失败!')
elif mul(5,6) != 30:
    print('mul(5,6)测试失败！')
elif mul(5,6,7) != 210:
    print('mul(5,6,7)测试失败!')
elif mul(5,6,7,8) != 1890:
    print('mul(5,6,7,9)测试失败')
else:
    try:
        print('mul()测试失败!')
    except TypeError:
        print('测试成功后!')
    
    
       
