#字典学习
person = {'name':'Obama','age':'10', 'sex':'男'}
#如果key不存在会报错
print(person['name'])
#如果key不存在可设置默认值
print(person.get('gender', 'default'))
      
