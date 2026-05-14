person = {'name':'xiaoran','age':18, 'sex':'男'}
#获得字典的值列表
print(person.values())
#获得字典的键列表
print(person.keys())
#获得字典的键值对列表
print(list(person.items()))

for key, value in person.items():
    print(key, value)
