#定义一个包含关键词的参数， 返回值为参数值
def plus(**kw):
    return kw
#调用
d1=plus()
d2=plus(x=1)
d3=plus(x=1, y=2)
#输出
print(d1)
print(d2)
print(d3)
