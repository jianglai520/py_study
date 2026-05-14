sum = 0   
n = 99
while n > 0:  #不要忘记：
    if n < 91:   #当n = 90 时，条件满足，执行break语句
        break   #break语句会结束当前循环
    sum = sum + n
    n = n -2
print(sum)
print("END")
