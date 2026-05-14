#完成Pet的类定义
class Pet:
    def __init__(self, name, age, Pet_type):
        self.name = name
        self.age = age
        self.Pet_type =Pet_type

    def get_name(self):
        return self.name
    def get_age(self):
        return self.age
    def get_Pet_type(self):
        return self.Pet_type
    
name = input("请输入宠物的名字：")
age = input("请输入宠物的年龄：")
Pet_type = input("请输入宠物的类型：")

pet = Pet(name, age, Pet_type)
pet.get_age()
pet.get_name()
print(pet.get_name())
      
