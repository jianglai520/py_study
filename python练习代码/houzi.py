class Monkey:
    def __init__(self, name, age):
        self.name = name  # 猴子的名字
        self.age = age    # 猴子的年龄（岁）
        self.energy = 100 # 初始能量值

    def eat(self, food):
        """猴子吃东西的行为"""
        print(f"{self.name}正在吃{food}！")
        self.energy += 20
        if self.energy > 100:
            self.energy = 100

    def climb_tree(self):
        """猴子爬树的行为"""
        if self.energy >= 15:
            print(f"{self.name}灵活地爬上了树！🌳")
            self.energy -= 15
        else:
            print(f"{self.name}太累了，需要先吃东西！")

    def __str__(self):
        return f"猴子[{self.name}]，年龄：{self.age}岁，能量：{self.energy}/100"

# 创建实例
sun_wukong = Monkey("孙悟空", 500)

# 调用方法
print(sun_wukong)
sun_wukong.climb_tree()
sun_wukong.eat("香蕉")
sun_wukong.climb_tree()
print(sun_wukong)
