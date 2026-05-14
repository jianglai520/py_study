new_dict = {1: "北京", 2: "上海"}
print(f"原始字典： {new_dict}")
new_dict[2] = "魔都"
print(f"直接修改键2： {new_dict}")
new_dict.update({1: "帝都", 3: "新增城市"})
print(f"批量修改后： {new_dict}")
#删除
test_del =  {1: '帝都', 2: '魔都', 3: '西安'}
print(f"原始字典： {test_del}")
