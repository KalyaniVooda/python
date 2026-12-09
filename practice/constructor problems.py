#Constructor
Q113.Write a program for Creating a Constructor in Python
class create:
    def __init__(self):
        self.name = input("enter name:")
        print("Name:",self.name)
ob = create()


Q114.Write a program for parameterized constructor Q117. Write a program for Positional Arguments in Python

class parameterized:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        print("NAME:",name, "| AGE:",age)
ob = parameterized("kalyani",21)

Q115. Write a program for Non-Parameterized Constructor in Python   Q116. Write a program for default constructor

class create:
    def __init__(self):
        self.name = input("enter name:")
        print("Name:",self.name)

ob = create()

Q118. Write a program for Keyword Arguments in Python

class parameterized:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        print("NAME:",name, "| AGE:",age)
ob = parameterized(age = 21,name = "kalyani")    
    

Q119.Write a program for Arbitrary Argument in Python
class numbers:
    def __init__(self,*args):
        print(args)
        print("Sum:", sum(args))
on = numbers(1,10,20)
on = numbers(20,9)

Q120. Write a program for Adding Attributes in Python

class parameterized:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        print("NAME:",name, "| AGE:",age)
ob = parameterized(age = 21,name = "kalyani")
ob.course = "python"
print(ob.course)]

Q121. Write a program for Count Objects Using Constructor in Python


class Student:
    count = 0                          

    def __init__(self, name):
        self.name = name
        Student.count += 1             
s1 = Student("Kalyani")
s2 = Student("Ravi")
s3 = Student("Anil")

print("Total objects created:", Student.count)























