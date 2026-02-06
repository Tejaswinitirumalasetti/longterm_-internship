def greet():
    print("Hii! I'm Teju.")
greet() 

def add(a,b,c):
    return a+b+c
x=add(6,5,4)    
print(x)

name="Tejaswini"
age=20
height=5.2
is_student="True"
print("name:",name)
print("age:",age)
print("height:",height)
print("is_student:",is_student)
#condition
if age>=18:
    print("You are an adult")
else:
    print("you are a minor")   


def greet(name="Guest", message="Welcome!"):
    print(f"Hello {name}, {message}")

greet()
greet("Tejaswini")
greet("Tejaswini", "Good to see you!")


def get_age_and_height():
    return 20,5.3
    age,height=get_age_and_height
print(age)
print(height)

def total(*args):
    print(*args)
total(1,2,3)

def demo(a,b,*args,**kwargs):
    print("a:",a)
    print("b:",b)
    print("*args",args)
    print("**kwargs:",kwargs)
demo(1,2,3,4,name="Teju", age=20)
  
#constructor
class Student:
    def __init__(self, name, age):   
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student("Tejaswini", 20)
s1.display()


#inheritance
class Animal():
    def sound(self):
        return "Animal makes sounds"
animal= Animal()
print(animal.sound())

#polymorphism
class Bird():
    def fly(self):
        return "Birds can fly"

class Penguin(Bird):
    def fly(self):
        return "Penguins cannot fly"

bird1 = Bird()
bird2 = Penguin()

print(bird1.fly())
print(bird2.fly())

#encapsulation
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   # private attribute

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)
account.deposit(500)
print("Current Balance:", account.get_balance())

#abstraction
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

sq = Square(5)
print("Area of Square:", sq.area())


