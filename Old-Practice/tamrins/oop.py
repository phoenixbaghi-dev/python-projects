# class student():
#     pass
# student1 = student()
# student2 = student()


# class Car():
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color


# car1 = Car("Toyota", "White")
# car2 = Car("BMW", "black")
# print(car2.color)

# class Dog():
#     def eat(self, food):
#         print("dog is eating", food)

#     def bark(self):
#         print("Woof! Woof!")


# dog1 = Dog()
# dog1.eat("Meat")
# dog1.bark()


# class Phone():
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

#     def show_info(self):
#         print(self.brand, self.model)


# Phone1 = Phone("Samsung", "S25")
# Phone2 = Phone("Apple", "iphone 17")
# print(Phone2.model)
# Phone1.show_info()


# class Vehicle():
#     def move(self):
#         print("moving...")


# class car(Vehicle):

#     def honk(self):
#         print("beep beep")


# car1 = car()
# car1.move()
# car1.honk()


# class Car():
#     def move(self):
#         print("car is driving")


# class Bike():
#     def move(self):
#         print("Bike is riding")


# car1 = Car()
# car1.move()
# bike1 = Bike()
# bike1.move()


# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def show_balance(self):
#         print(self.__balance)


# BankAccount1 = BankAccount(1000)
# BankAccount1.deposit(500)
# BankAccount1.show_balance()


# class BankAccount():
#     def __init__(self, name,  balance):
#         self.name = name
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def show_balance(self):
#         print(self.__balance)


# Ali = BankAccount("Ali", 1000)
# Ali.deposit(500)
# Ali.show_balance()

# class Student():
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade

#     def show_info(self):
#         print(f"\nname: {self.name}\nage: {self.age}\nGrade: {self.grade}")

#     def update_grade(self, new_grade):
#         self.grade = new_grade

#     def is_passed(self):
#         if self.grade >= 10:
#             print("Passed")
#         else:
#             print("Failed")

#     def update_age(self, new_age):
#         self.age = new_age


# students = [
#     Student("Ali", 14, 8),
#     Student("Sara", 15, 15),
#     Student("Baghi", 14, 20)
# ]

# students.append(Student("Reza", 16, 18))
# students.append(Student("David" , 16 , 12))

# for student in students.copy():
#     if student.name == "Sara":
#         students.remove(student)

# for student in students:
#     if student.name == "Reza":
#         student.update_age(17)

# for student in students:
#     student.show_info()


# inputt = input("Enter student name: ")
# new_grade = int(input("Enter new grade: "))

# for student in students:
#     if inputt == student.name:
#         student.update_grade(new_grade)
#         print("Grade updated!")
#         break
# else:
#     print("Student not found!")

# for student in students:
#     student.show_info()

# for student in students:
#     student.is_passed()


class BankAccount():
    def __init__(self, owner, balance, account_type):
        self.owner = owner
        self.balance = balance
        self.account_type = account_type

    def getBalance(self):
        print(f"\nAccount {self.owner} balance = {self.balance:.2f}")

    def show_info(self):
        print(
            f"\nname : {self.owner}\nbalance : {self.balance}\naccount_type : {self.account_type}"
        )

    def deposit(self, amount):
        self.balance += amount
        print("\nDeposit completed")
        self.getBalance()

    def checktn(self, amount):
        if amount <= 0:
            return False

        if self.balance >= amount:
            return True
        else:
            return False

    def withdraw(self, amount):
        if self.checktn(amount):
            self.balance -= amount
            print("Withdrawal completed")
            self.getBalance()
        else:
            print("Not enough balance!")


account1 = BankAccount("Ali", 1000, "Savings")
account2 = BankAccount("Reza", 500, "Student")

account1.deposit(500)
account2.deposit(200)

account1.withdraw(300)
account2.withdraw(700)

account1.show_info()
account2.show_info()
