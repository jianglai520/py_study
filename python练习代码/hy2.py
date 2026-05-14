#输出100以内的所有素数
#当坚持不下去的时候，试着回头想想，想想那些不堪以及失败，想想你当初的愿望，所以加油，以注释的形式出现，也希望当以后的你看到当时写的代码上这红色的鼓励的自己的话，加油
for num in range(2,101):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, end=' ')
