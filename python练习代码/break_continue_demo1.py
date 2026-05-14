#创建一个1~1000的数组， 循环遍历数组中的数字， 如果能同时被3和5整除， 则输出
#只输出6个数
my_list=list(range(1, 1000))
times=0
for num in my_list:
    if num%3==0 and num%5==0:   #可被3和5整除
        print(num)
        times=times+1
    else:
        continue
    if times==6:  #只输出6个数
        break
