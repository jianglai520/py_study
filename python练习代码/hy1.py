#输入一个数，并判断其是否为质数
num = int(input("请输入一个数："))

if num <=1:
    print(f"{num}不是质数")

else:
    for i in range(2, num):
        if num % i == 0:
            print(f"{num}不是质数")
            break  #终止循环
    else:
        print(f"{num}是质数")
