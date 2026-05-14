seasons = ['春', '夏']
enum = enumerate(seasons, start=100)
#直接打印
print("\nenumerate直接打印：", enum)
#转换为列表
print("list转换结果：", list(enum))
#重新创建后for循环遍历
enum = enumerate(seasons, start=100)
print("for循环遍历：")
for item in enum:
    print(item, end='')
#重新创建后next()获取
enum = enumerate(seasons, start=100)
print("\nnext获取：")
print(next(enum))
print(next(enum))
print(list(enum))
