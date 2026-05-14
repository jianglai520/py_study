#定义元组
my_tuple = (10,20,30)
my_tuple = ((10,20,30), (100,200,300))
#遍历
for ele in my_tuple:
    for val in ele:
        print(val)

#查找
my_tuple = (10,20,30)
#判断元素是否存在
if my_tuple.count(20) > 0:
    index = my_tuple.index(20)
    print('元素的位置:', index)


if 20 in my_tuple:
    index = my_tuple.index(20)
    print('元素的位置:',index)
    
