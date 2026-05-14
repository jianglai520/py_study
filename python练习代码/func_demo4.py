#用户在控制台输入一个数值n, 设计函数计算前n项的平方和
n=int(input("输入一个数值n:"))
def power_add(n):   #定义函数
    #定义总和
    sum=0
    #for循环遍历
    for i in range(1,n+1):
        sum=sum+pow(i,2)  #pow(i,2)表示i的平方， pow(a,b)表示a的b次方
    print("前n项的平方和为",sum)
#调用函数
power_add(n)
    
