dict_00 = {1: "北京", 2: "上海"}
print(dict_00)
print(f"原始字典为：{dict_00}\n")
dict_00[3] = "广州"
print(f"添加键3后： {dict_00}")
#合并字典
dict_00.update({4: "深圳", 5: "杭州"})
print(f"使用update合并字典: {dict_00}")
#合并可迭代对象
dict_00.update([(6, "成都"), (7, "重庆")])
print(f"使用update合并可迭代对象： {dict_00}")
#关键字参数 传参的方式
dict_00.update(wuhan="武汉", xian="西安")
print(f"使用update关键字传参方式： {dict_00}")
