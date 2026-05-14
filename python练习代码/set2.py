#创建一个空的集合
my_set = set()
#add()函数向set中添加元素
my_set.add(10)
my_set.add(20)
my_set.add(30)
#打印set集合
print(my_set)

#update()函数添加多个元素
my_set.update([60,40,80,90])
my_set.update((160,140,180,190))
my_set.update('hello')
#如果添加的元素是一个字典， 那么将字典的key添加到集合中
# my_set.update({"name": "smith", "age":1030})
print(my_set)
