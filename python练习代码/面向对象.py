# # # # # # # #定义一个Pet的类
# # # # # # # class Pet:
# # # # # # #     def __init__(self, name, animal_type, age):
# # # # # # #         self.name = name
# # # # # # #         self.animal_type = animal_type
# # # # # # #         self.age = age
# # # # # # #
# # # # # # #
# # # # # # class human:
# # # # # #     age = 0
# # # # # #     height = ""
# # # # # #     weight = ""
# # # # # #     name = ""
# # # # # #
# # # # # # class teacher(human):
# # # # # #     school = ""
# # # # # #     number = ""
# # # # # #     grade = ""
# # # # # #
# # # # # # class child(human):
# # # # # #     mother = ""
# # # # # #     father = ""
# # # #
# # # #
# # # #
# # # # # class Student:
# # # # #     def __init__(self, name, age, id):
# # # # #         self.name = name
# # # # #         self.age = age
# # # # #         self.id = id
# # # # #     #定义类函数
# # # # #     def introduce(self):
# # # # #         print(f"我的名字是：{self.name}, 年龄是：{self.age}, 学号为：{self.id}")
# # # # #
# # # # # #实例化对象
# # # # # s1 = Student("校花", 10, "9999999999999")
# # # # # s1.introduce()
# # # # # s2 = Student("校霸", 999, "66o666666o6")
# # # # # s2.introduce()
# # # # #
# # # # #定义类
# # # # class Student:
# # # #     # def __init__(self, gender, age):
# # # #         self.gender = gender
# # # #         self.age = age
# # # #
# # # # s1 = Student("张三", 19)
# # # # print(s1.gender, s1.age)
# # # #
# # # #
# # # #
# # # #
# # # #
# # # #
# # # from py.if5 import name2
# # #
# # #
# # # #定义一个Pet类
# # # class Pet:
# # #     def __init__(self, name, animal_type, age):
# # #         self.__name = name
# # #         self.__animal_type = animal_type
# # #         self.__age = age
# # #
# # #     def set_name(self, name):
# # #         self.__name = name
# # #
# # #     def set_animal_type(self, animal_type):
# # #         self.__animal_type = animal_type
# # #
# # #     def set_age(self, age):
# # #         self.__age = age
# # #
# # #     def get_name(self):
# # #         return self.__name
# # #
# # #     def get_animal_type(self):
# # #         return self.__animal_type
# # #
# # #     def get_age(self):
# # #         return self.__age
# # #
# # # name = input("请输入名字：")
# # # animal_type = input("请输入动物类型：")
# # # age = input("请输入年龄：")
# # #
# # # pet = Pet(name, animal_type, age)
# # # print(pet.get_name())
# # # print(pet.get_animal_type())
# # # print(pet.get_age())
# # #
# #
# # # 定义一个Car类
# # class Car:
# # #     def __init__(self, year, model, make, speed):
# # #         self.year = year
# # #         self.model = model
# # #         self.make = make
# # #         self.speed = speed
# # #
# # #     def accelerate(self):
# # #         self.speed += self.speed
# # #     def brake(self):
# # #         self.speed -= self.speed
# #         if self.speed < 0:
# #             self.speed = 0
# #     def get_speed(self):
# #         return self.speed
# #
# # year = input("请输入年份：")
# # model = input("请输入车型：")
# # make = input("请输入制造商：")
# # speed = float(input("请输入速度："))
# # my_car = Car(year, model, make, speed)
# #
# # for i in range(5):
# #     my_car.accelerate()
# #     print(my_car.get_speed())
# #
# # for i in range(5):
# #     my_car.brake()
# #     print(my_car.get_speed())
#
# class F:
#     def __init__(self, count = 0):
#         self.count = count
#
# def g(c, n):
#     c = F(n)
#     n = 3
#
# def h(c):
#     global n
#     c.count += n
#     n = n + 2
#
# c = F()
# n = 3
# h(c)
# print(c.count)
# print(n)
# g(c, n)
# print(c.count)
# print(n)
#
# #继承
# #创建动物类
# class animal:
#     def __init__(self):
#         self.name = None
#     def eat(self):
#         print(f"{self.name}在吃饭")
#     def drink(self):
#         print(f"{self.name}在喝水")
#
# #创建猫类，继承于动物类
# class Cat(animal):
#     def __init__(self, name, age):
#         super().__init__()
#         self.name = name
#         self.age = age
#     def introduce(self):
#         print(f"小猫的名字为：{self.name}, 小猫的年龄为：{self.age}")
#
# #实例化对象
# cat = Cat("小明", 19)
# cat.drink()
# cat.introduce()
# cat.eat()
#

#多态的实现
class A:
    def prt(self):
        print("A")

class B(A):
    def prt(self):
        print("B")

class C(A):
    def prt(self):
        print("C")

class D(A):
    pass

class E(A):
    def prt(self):
        print("E")

class F:
    pass
def test(arg):
    arg.prt()

a = A()
b = B()
c = C()
d = D()
e = E()
f = F()

test(a)
test(d)
test(e)
test(d)
test(e)
test(f)