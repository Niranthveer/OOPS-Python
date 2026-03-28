#NOTES:
"""
Class : a class is a blueprint from which the objects are created

Object: an object is an instance of a class which consists of data
members(attributes) and member functions (methods)

*) from a class multiple object instances can be created



"""







"""
class Car:
  def __init__(self,name,model,year,color,for_sale):
    self.name=name
    self.model=model
    self.year=year
    self.color=color
    self.for_sale=for_sale
    
    
  def drive(self):
    print(f"You can drive {self.color} {self.name}")
    
  def stop(self):
    print(f"You can stop {self.color} {self.name}")
    
  def describe(self):
    print(f"This is a {self.color} {self.name} {self.model} of the year {self.year} and it is {self.for_sale}")
    
car1=Car("Mustang","GT",2024,"red",False)
car2=Car("Ferrari","SX",2023,"blue",True)
car3=Car("Tesla","Y",2023,"black",True)

print(car1.name)
print(car1.model)
print(car1.year)
print(car1.for_sale)

print("\n")

print(car2.name)
print(car2.model)
print(car2.year)
print(car2.for_sale)

print("\n")

print(car3.name)
print(car3.model)
print(car3.year)
print(car3.for_sale)



car1.drive()
car2.stop()
car3.drive()
car1.describe()
car2.describe()
car3.describe()


"""







#CLASS VARIABLES 

"""
are the variables which are created outside the constructor and can be accessed throughout the class

they can be accessed by all the instances (ie, all the objects) of the class

syntax : className.classVariable


"""


"""
class Student:
  
  graduating_year=2026
  student_count=0
  def __init__(self,name,age):
    self.name=name
    self.age=age
    Student.student_count+=1
    
s1=Student("Niranth",22)
s2=Student("Kushal",21)
s3=Student("Ram",23)
s4=Student("ABC",23)

print(f"There are {Student.student_count} students in the class  who are graduating in the year {Student.graduating_year}")
print(s1.name)
print(s2.name)
print(s3.name)
print(s4.name)

"""












#INHERITANCE

"""
it is the phenomenon of child class acquiring the properties(properties and methods) of a base parent class

*) helpful for code reusability and extensibility


 
"""



class Animal:
  def __init__(self,name,is_alive):
    self.name=name
    self.is_alive=True
    
  def sleep(self):
    print(f"{self.name} is eating")
    
  def eat(self):
    print(f"{self.name} is sleeping")
    
  def run(self):
    print(f"{self.name} is running")
    
class Dog(Animal):
  def speak(self):
    print("Woof")

class Tiger(Animal):
  def speak(self):
    print("Growl")

class Lion(Animal):
  def speak(self):
    print("Roar")



dog=Dog("Mafia",True)
tiger=Tiger("Starky",True)
lion=Lion("Babbar",True)


print(dog.name)
print(tiger.name)
print(lion.name)

print("\n")

dog.sleep()
dog.eat()
dog.run()
print("\n")

# tiger.eat()
# tiger.sleep()
# tiger.run()
# print("\n")
# lion.eat()
# lion.sleep()
# lion.run()



dog.speak()
tiger.speak()
lion.speak()