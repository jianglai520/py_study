#插入元素分为两种：尾部插入 指定位置插入

#创建空列表
my_list = []
#向列表中添加元素
my_list.append(10)
my_list.append('Obama')
#在指定位置插入元素
my_list.insert(1,20)
#输出内容
print(my_list)
#创建新的列表
new_list = [100, 200, 300]
#合并两个列表
my_list.extend(new_list)
print(my_list)
#删除所有元素
my_list.clear()
#显示列表中还剩多少元素
print(len(my_list))
