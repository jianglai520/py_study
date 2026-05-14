# #lambda学习
# g = lambda x, y: x ** y
# print(g(2, 3))

# a = lambda x, y, z= 2: x + y + z
# print(a(1, 2, 3))
# print(a(1, 2))
# print(a(1))   #报错



def f(a, b = 1, c=[]):
    a,b = b,a
    c = [] if c is None else c
    c.append(a)
    return c

print(f(1, 2, []))  #[2]
print(f(3, 4, [5])) # [5,4]
# print(f(6, c = [7, 8])) #报错
print(f(0, 1)) #[1]
print(f(2, 3)) #[1, 3],此处要注意，并非[3],这是由于默认参数的“可变对象陷阱”导致 当第一次调用f(0, 1)时，c变为[1], 并没有重新初始化变为空列表
