class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
        
    def printname(self):
        print(self.firstname, self.lastname)
            
x = Person("John", "Doe")
x.printname()
     
class Student(Person):
    pass
X = Student("Mike", "Olsen")
x.printname()
     
class Student(Person):
   def __init__(self, fname, lname):
        Person.__init__(self, fname, lname)
        
class Student(Person):
   def __init__(self, fname, lname):
       super().__init__ (fname, lname)  

class Student(Person):
    def __init__(self, fname, lname):
        super().__init__(fname, lname)
        self.graduationyear = 2019
        
class Student(Person):
    def __init__(self, fname,lname, year):
        super().__init__(fname, lname)
        self.graduationyear = year
        
x = Student("Mike", "Olsen", 2019)
print(x.firstname)
print(x.lastname)
print(x.graduationyear)

class Student(Person):
    def __init__(self, fname, lname, year):
        super(). __init__(fname, lname)
        self.graduationyear = year
        
    def welcome(self):
        print("welcome", self.fname, self.lname, "to the class of", self.graduationyear)