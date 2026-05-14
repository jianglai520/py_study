import random   #random表示随机数

user_quan = int(input('请出拳 石头（0）、剪刀(1)、布(2):'))

computer_quan = random.randint(0,2)  #使用random.randint生成0-2的随机整数作为电脑的选择
if (user_quan == 0 and computer_quan == 1) or \
   (user_quan == 1 and computer_quan == 2) or \
   (user_quan == 2 and computer_quan == 0):
    print('你赢了')
elif user_quan == computer_quan:
    print('平手')
else:
    print('您输了')
