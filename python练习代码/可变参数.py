#可变参数的学习
def calc(numbers):
    sum = 0
    for n in numbers:
        sum = sum + n * n
    return sum  #此行一定要与for语句对齐，否则最后输出结果会大相径庭
print(calc([1,2,3]))
print(calc([1,2,3,4]))
