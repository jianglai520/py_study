#列表元素排序
import random

my_list = []
#产生一个包含10个随机数的列表
i = 0
while i < 10:
    random_number = random.randint(1, 100)
    my_list.append(random_number)
    i += 1


#打印列表中的元素
print('my_list:', my_list)
#对列表中的反转
my_list.reverse()
#打印列表中的元素
print('my_list:', my_list)
#对列表中的元素排序， 默认升序
my_list.sort()
print('my_list:', my_list)
#对列表中的元素排序， 降序排列
my_list.sort(reverse=True)
print('my_list:', my_list)
