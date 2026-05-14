# def f(a, b):
#     global x
#     a, b = b, a
#     print(f"a, b = {(a, b)}")
#     x.append(b - a)

# def g():
#     global a, b 
#     a = a + 1
#     b = b - 1
#     f(a, b)

# x = []
# a, b = 2, 3
# for i in range(2):
#     f(a, b)
#     print(x)
# for i in range(2):
#     g()
# print(x)

def f(a, b = 1, *p, **q):
    print(a, b, p, q)

f(10)
f(20, 30)
f(c = 1, b = 2, a = 3)
f(1, 2, 3, 4, d = 5)