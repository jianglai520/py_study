#自定义一个my_len()函数
def my_len(str):
    length = 0
    for c in str:
        length = length + 1
    return length
#调用自定义的my_len()函数
length=my_len("http//lingxiaogang")
print(length)
#再次调用my_len()函数
length=my_len("http///lingxiaogang")
print(length)
