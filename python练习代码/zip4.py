names = ["周周", "拍拍", "语言"]
ages = [31, 22, 18]
cities = ["长沙", "杭州", "深圳"]

for name, age, city in zip(names, ages, cities):
    print(f"{name}今年{age}岁，来自{city}")
