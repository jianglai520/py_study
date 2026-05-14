#函数的参数
def my_sum(start, end):
    my_start = start
    my_end = end
    my_sum = 0
    while my_start <= my_end:
        my_sum = my_sum + my_start
        my_start += 1

    print("%d~%d的累加和为：%d" % (start, end, my_sum))

#函数调用
my_sum(2,50)
