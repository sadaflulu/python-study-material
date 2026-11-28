#instinict varaible
#Eg:1
# class Student:

#     def __init__(self,name,age,course):
#         self.name=name
#         self.age=age
#         self.course=course

#     def login(self):
#         print(self.name,"has login in succesfully")

#     def logout(self):
#         print(self.name,"has logout succesfully")

#     def display(self):
#         print("name:",self.name)
#         print("age:",self.age)
#         print("course:",self.course)

# studenet1=Student("sadaf",18,"aipa")
# studenet2=Student("lulu",18,"aipa")
# print("student1 details")
# studenet1.login()
# studenet1.logout()
# studenet1.display()

# print()

# print("student2 details")
# studenet2.login()
# studenet2.logout()
# studenet2.display()

# eg2
# class Employeename:
#     def __init__(self,name,employeeid,salary):
#         self.name=name
#         self.employeeid=employeeid
#         self.salary=salary
#     def display(self):
#         print("name:",self.name)
#         print("employeeid:",self.employeeid)
#         print("salary:",self.salary)
#     def work(self):
#         print(self.name,"work very well")



# Employeename1=Employeename("sadaf",111,10000)
# Employeename2=Employeename("lulu",123,12000)

# print("employee details")
# Employeename1.display()
# Employeename1.work()

# print()
# Employeename2.display()
# Employeename2.work()


# #class variable #a common print statment can given outside method and inside class
# class Car:
#     wheels=4
#     def __init__ (self,brand,color):
#         self.brand=brand
#         self.color=color
#     def display(self):
#         print("car barnd:",self.brand)
#         print("car color",self.color)
#         print("wheel no:",self.wheels)

    
# car1=Car("toyato","red")
# car2=Car("honda","green")
         
# print("first car details")
# car1.display()
# print()
# print("second car details")
# car2.display()

#encapusaltion
#public example
#accessing a variable inside the class

# class bankaccountaaaaa:
#     def __init__(self):
#         self.name="sadaf"
#     def display(self):
#         print("Account holder",self.name)
# account=bankaccountaaaaa()
# account.display()

# #accessing a variable outside the
# class bankaccountaaaaa:
#     def __init__(self):
#         self.name="sadaf"
   
        
# account=bankaccountaaaaa()
# print("Account holder:",account.name)

# # private ()
# class bankaccount:
#     def __init__(self):
#         self.name="sadaf"
#         self._balance=5000
#         self.__pin=1234
#     def access_pin(self):
#         print(self.__pin)


# account=bankaccount()
# account.access_pin()
# print(account.name)
# print(account._balance)

#qstn)output should be 
# account holder :"sruthi"
# oldbalance:____
# updatedbalance=____

# input:
# class bankaccount:
#     def __init__(self):
#         self.name="sadaf"
#         self.oldbalance=5000
#         self.deposit=50000
#     def display(self):
#         print("account holder:",self.name)
#         print("old balance:",self.oldbalance)
#         print("updated balance:",self.deposit+self.oldbalance)

# account=bankaccount()
# account.display()
#or
# class BankAccount:

#     def __init__(self,name, balance):
#         self.name=name
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def display(self):
#         print("name:",self.name)
#         print("Balance:", self.__balance)


# account = BankAccount("sadaf",1000)

# account.deposit(500)

# account.display()
#inheritance
#parental class(def_init__ kodukathe varibales illathond aan)
# class animal:
    
#     def eat(self):
#         print("animal can eat")

#     def sleep(self):
#         print("animal can sleep")
# #child class
# class dog(animal):
#     def bark(self):
#         print("Dog can bark")

# #creating object

# d=dog()
# #calling parental method
# d.eat()
# d.sleep()
# #calling child method
# d.bark()

#eg2
#parental class
# class vehicle:
#     def __init__(self,brand):
#         self.brand=brand
#     def display_brand(self):
#         print("brand:",self.brand)
# #child class
# class car(vehicle):
#     def show_fuel(self):
#         print("fuel type: petrol")
# #creating object
# c=car("toyata")

# c.display_brand()
# c.show_fuel()

#eg 3 (super function,parental class illathe child class indavum edhelu function)
# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def display__person(self):
#         print("name:",self.name)
#         print("age:",self.age)
# class Student(Person):
#     def __init__(self, name, age,course):
#         super().__init__(name, age)
#         self.course=course
#     def display__Student(self):
#         print("course:",self.course)

# s=Student("Amal",21,"python")
# s.display__person()
# s.display__Student()

#eg 4 method overriding
#parent class
# class Animal:
#     def sound(Self):
#         print("animals make sound")
# #child class
# class Dog(Animal):
#     def sound(self):
#         print("dog barks")
# #another child class
# class Cat(Animal):
#     def sound(self):
#         print("cat meows")

# #creating objects
# a=Animal()
# d=Dog()
# c=Cat()

# #calling method
# a.sound()
# d.sound()
# c.sound()



#polymorphism
# class dog:
#     def sound(self):
#         print("dog barks")
# class cat:
#     def sound(self):
#         print("dog meows")
# class cow:
#     def sound(self):
#         print("dog moose")

# d=dog()
# c=cat()
# co=cow()

# d.sound()
# c.sound()
# co.sound()
#3 types
#lab55
#method overloading
# class printer:
#     def print_message(self,message,times=1):
#         for i in range(times):
#             print("hello")
# #example usage
# if __name__=="__main__":
#     Printer=printer()
#     Printer.print_message("hello")
#     Printer.print_message("hello",3)
#lab 55 b
#method overriding
# class Animal:
#     def speak(self):
#         return "animal speaks"
# class Dog(Animal):
#     def speak(self):
#         return"barks"
# class cat(Animal):
#     def speak(self):
#         return"meows"
# def make_animal_speaks(Animal):
#     print(Animal.speak())
# if __name__=="__main__":
#     dog=Dog()
#     Cat=cat()
#     make_animal_speaks(dog)
#     make_animal_speaks(Cat)

#ducktyping(doubt)
#lab 55c
# class Bird:
#     def fly(self):
#         return"flying high"
    
# class airplane:
#     def fly(self):
#         return"flying through the skies"
    
# def let_it_fly(entity):
#     print(entity.fly())

# if __name__=="__main__":
#     bird=Bird()
#     Airplane=airplane()
#     let_it_fly(bird)
#     let_it_fly(Airplane)

#simple inventory  managment  system using super()class
# class item:
#     def __init__(self,name,quantity):
#         self.name=name
#         self.quantity=quantity
#     def display(self):
#         print(f"item:{self.name},quantity:{self.quantity}")
# class perishableitem(item):
#     def __init__(self, name, quantity,expiration_date):
#         super().__init__(name, quantity)
#         self.expiration_date=expiration_date
#     def display(self):
#         super().display()
#         print(f"expiration Date:{self.expiration_date}")
# class Nonperishableitem(item):
#     def display(self):
#         super().display()
#         print("this is a non-perishable item.")
# #create instances of each class
# apple=perishableitem("apple",10,"2024-10-15")
# canned_beans=Nonperishableitem("Canned Beans",20)
# #display item details
# print("perishable item Details:")
# apple.display()
# print("\nNon-perishable item Details:")
# canned_beans.display()

#abstraction is implemented using:
#1.abstract class
#2.abstract method

#abc-abstract base classes
# from abc import  ABC,abstractmethod
# #abstract class
# class payment(ABC):
#     @abstractmethod
#     def pay(self,amount):
#         pass
# class googlepay(payment):
#     def pay(self,amount):
#         print(f"google pay {amount} payed succesfull")
# class upi(payment):
#     def pay(self,amount):
#         print(f"upi {amount} is done")
# class phonepe(payment):
    
#     def pay(self,amount):
#         print(f"phone pay {amount} payed succesfull")
# #creating object
# g=googlepay()
# u=upi()
# p=phonepe()

# #calling
# g.pay(1000)
# u.pay(2000)
# p.pay(3000)

#example 2
# from abc import ABC,abstractmethod
# class ATM(ABC):
#     @abstractmethod
    
#     def withdraw(self):
#         pass
# class SBI(ATM):
#     def withdraw(self):
#         print("SBI: money withdraw succesfully")
# class FEDERAL(ATM):
#     def withdraw(self):
#         print("federal: money withdraw succesfully")
# class HDFC(ATM):
#     def withdraw(self):
#         print("Hdfc: money withdraw succesfully")
# #creating object
# s=SBI()
# f=FEDERAL()
# h=HDFC()
# #calling
# s.withdraw()
# f.withdraw()
# h.withdraw()

#lab 53
from abc import ABC,abstractmethod
class BillingRecord(ABC):
    @abstractmethod
    def get_BILL(self):
        pass
    @abstractmethod
    def Updated_bill(self,amount):
        pass
#defining concrete classes
class patientbilling(BillingRecord):
    def __init__(self,patient_id,patient_name,patient_amount,billing_amount=0):
        self.patient_id=patient_id
        self.patient_name=patient_name
        self.patient_amount=patient_amount
        self.billing_amount=billing_amount
    def get_BILL(self):
        return {
            "patient id":self.patient_id,
            "patient name":self.patient_name,
            "billing amount":f"₹{self.billing_amount:2f}"
        }
    def Updated_bill(self, amount):
        if amount>0:
            self.billing_amount+=amount
            print(f"billing amount updated by ₹{amount:.2f}.new amount is ₹{self.billing_amount:.2f}.")
        else:
            print("amount to update must be positive")
if __name__=="__main__":
    patient_bill=patientbilling(
        patient_id="POO1",
        patient_name="ramar",
        patient_amount=150.0,
        billing_amount=150.0
    )
print("initial bill details:")
print(patient_bill.get_BILL())
patient_bill.Updated_bill(50.00)
print("\nupdated bill details:")
print(patient_bill.get_BILL())