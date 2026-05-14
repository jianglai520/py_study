#获取用户输入
n = int(input("请输入一个整数："))

#创建一个空列表来存储素数
primes = []

for num in range(2,n+1):   #生成2到n的数字序列
    for i in range(2,num):  
        if num % i == 0:
            break

    else:
        primes.append(num)

#输出
print("素数：",primes)
print("总数：",len(primes))

n = int(input("请输入一个整数："))

primes = []

for num in range(2,n):
    for i in range(2,num):
        if num % 2 == 0:
            break

    else:
        primes.append(num)

print(primes)
print(len(primes))


