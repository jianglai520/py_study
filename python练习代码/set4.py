#集合的交集和并集
my_set1 = set([1, 2, 3, 4, 5])
my_set2 = set([3, 4, 5, 6, 7])

#求两个集合的并集
new_set1 = my_set1.union(my_set2)
#或者
new_set2 = my_set1 | my_set2
print(new_set1)
print(new_set2)

#求两个集合的交集
new_set3 = my_set1.intersection(my_set2)
#或者
new_set4 = my_set1 & my_set2
print(new_set3)
print(new_set4)
