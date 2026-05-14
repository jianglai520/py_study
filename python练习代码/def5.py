def my_add(num1, num2):
    result = num1 + num2
    return result

#使用一个变量保存函数执行的结果
my_add_result = my_add(10, 20)
#使用结果进行下一步计算
finish_result = my_add_result + 100
#输出最后结果
print('最终结果为:', finish_result)
