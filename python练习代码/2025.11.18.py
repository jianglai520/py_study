#定义阶乘函数
# def func(n):
#     factorial = 1
#     for i in range(1, n):
#         factorial *= i
#         i += 1
#     return factorial

# func(3) 
# print(func(3))


# #定义函数，计算并返回一个整数的各位数字之和
# def func(n):
#     a = str(n)
#     sum_up = 0
#     for i in a:
#         sum_up += int(i)
#     return sum_up

# print(func(32))
        
#要求输入大于1的正整数，返回这个数的最大质因子
# def func(n):
#     i = 2
#     max_prime_factor = 1
#     while i * i <= n:
#         if n % i != 0:
#             i += 1
#         else:
#             max_prime_factor = i
#             n = n // i
    
#     if n > 1:
#         max_prime_factor = n
#     return max_prime_factor

# print(func(18))


#用户逐个录入学生的姓名和成绩，并对录入的学生成绩按成绩由高到低排序，要求不能使用字典存储
# sorted_student_score = []

# while True:
#     input_data = input("请输入学生姓名和成绩（使用英文逗号隔开）：")
#     if input_data == "Enter":
#         break
#     name, score = input_data.split(",")
#     score = int(score)
#     sorted_student_score.append((score, name))
#     sorted_student_score.sort(reverse = True)
    
# print(sorted_student_score)


#对用户输入一段英文（由小写英文单词以及标点符号组成）进行分析，找出其中出现次数最多的10个单词以及它们出现的次数