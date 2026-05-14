def person(name, age, **kw):
    print('name:', name, 'age:', age, 'other:', kw)
print(person('Lingxiaogang', 18))
print(person('Lingxiaogang',18, city='Lanzhou'))

