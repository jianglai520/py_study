x = [1, 2]
y = ['a', 'b']
zipped = zip(x, y)
#直接打印
print("zip直接打印：", zipped)
#转换为列表
print("list转换结果:", list(zipped))
#重新创建后 for循环遍历
zipped = zip(x, y)
print("for循环遍历：")
for pair in zipped:
    print(pair, end=' ')
#重新创建后 next()获取
zipped = zip(x, y)
print("next获取：")
print(next(zipped))
print(next(zipped))
print(list(zipped))
