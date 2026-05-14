#set应用
#统计字符串中字符的个数
my_string = input("请输入任意字符串：")
#先对字符串去重,即去掉重复的元素，set中元素不能重合
new_string = set(my_string)
#字典记录字符出现次数
my_count = {}
#遍历new_string
for ch in new_string:
    my_count[ch] = my_string.count(ch)
#输出结果
print(my_count)
