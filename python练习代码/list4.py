my_list = [10,20,30,40]
#要修改的值
old_value = 40
#更新的值
new_value = 100
#判断要修改的值是否存在
if my_list.count(old_value):
    #获得指定值的位置
    position = my_list.index(old_value)
    #根据值来修改元素
    my_list[position] = new_value

print(my_list)
