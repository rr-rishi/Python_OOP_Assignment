# Python OOP Mini Assignment

# Student Name: Rishi
# Q1: Class and Object

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display_info(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)


# Create object
student1 = Student("Rahul", 101, 85)

# Call method
student1.display_info()

# Q2: Inheritance

class Person:
    def greet(self):
        print("Hello! Welcome.")


class Teacher(Person):
    def __init__(self, subject):
        self.subject = subject

    def show_subject(self):
        print("Subject:", self.subject)


# Create object
teacher1 = Teacher("Python Programming")

# Call methods
teacher1.greet()
teacher1.show_subject()

# Q3: Encapsulation

class BankAccount:
    def __init__(self):
        self.__balance = 0

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def get_balance(self):
        return self.__balance


# Test account
account = BankAccount()

account.deposit(5000)
account.withdraw(2000)

print("Current Balance:", account.get_balance())


# Q4: Polymorphism

class Dog:
    def sound(self):
        print("Dog says: Bark")


class Cat:
    def sound(self):
        print("Cat says: Meow")


# Create objects
dog = Dog()
cat = Cat()

# Polymorphism using loop
animals = [dog, cat]

for animal in animals:
    animal.sound()
    