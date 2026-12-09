#Q106.Write a program for Creating an Object

'''class object:
    print("class is created")
ob = object()

Write a program for Accessing Class Member Using Object

class member:
    def method(self):
        print("accessing class member using object")
ob = member()
ob.method()

Q109. Write a program for Self Variable

class python:
    def pyth(self):
        self.name = input("enter name:")
ob = python()
ob.pyth()
print("pyhton class")

Q110. Python Program to Store Employee Details using Class

class employee:
    def details(self):
        print("please fill these details")
        self.name = input("enter name of employee:")
        self.age = int(input("enter age of employee:"))
        self.role = input("enter role of employee:")
        self.experience = int(input("enter experience of employee:"))

    def display(self):
        print("----Employee Details---")
        print("Name: ",self.name)
        print("Age : ",self.age)
        print("Role: ",self.role)
        print("Experience: ",self.experience)
em = employee()
em.details()
em.display()


Q111.Write a program for simple custom class which stores information about a person

class person:
    def details(self):
        print("Please enter your details")
        self.name = input("enter your name:")
        self.age = int(input("enter your age:"))
        self.gender = input("enter your gender:")
    def display(self):
        print("----personal Details---")
        print("Name: ",self.name)
        print("Age : ",self.age)
        print("Gender: ",self.gender)
pe = person()
pe.details()
pe.display()





















