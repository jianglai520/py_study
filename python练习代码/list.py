#用户输入10个数值，数值直接以空格间隔，找出里面大于所有数的平均数的那些数值
nums = input("请输入10个数值（以空格间隔）：").split()

result = [float(i) for i in nums]

total_average = sum(result) / 10

special_num = [float(num) for num in result if float(num) > total_average]
print(special_num)
