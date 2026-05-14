import random   #导入random模块用于随机数生成

#定义一个列表用来存储8位老师的名字
teacher_list = []   #创建一个空列表，命名用下划线命名法，符合PEP8规范
i = 0
while i < 8:
    teacher_name = '老师' + str(i + 1)
    teacher_list.append(teacher_name)
    i += 1


#定义学校并包含3个办公室
school = [[], [], []]
#获取每个老师并随机分配办公室
for teacher in teacher_list:
    office_number = random.randint(0,2)
    school[office_number].append(teacher)
#打印各个办公室的老师列表
for office in school:
    for teacher in office:
        print("%s" % teacher, end="")
    print('\n' + '*' *20)


                           
                           
