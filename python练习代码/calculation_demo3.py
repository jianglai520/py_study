#关系运算符的使用
#用户输入a、b、c三个整数， 判断大小关系
a=int(input("输入一个整数："))
b=int(input("输入一个整数："))
c=int(input("输入一个整数："))

print(a>b and a<c)
print(a==b and b>c)
print(a<b or a<c)
print(not a>b)
print(not c<=a)
