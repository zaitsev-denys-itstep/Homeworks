

#homework 3
#1
# class Task:
#     def __init__(self, title, description, deadline):
#         self.title = title
#         self.description = description
#         self.deadline = deadline
#         self.completed = False
#
#     def mark_completed(self):
#         self.completed = True
#
#     def __str__(self):
#         status = "Виконано" if self.completed else "Не виконано"
#         return f"{self.title} | {self.deadline} | {status}"
#
#
# class TaskManager:
#     def __init__(self):
#         self.tasks = []
#
#     def add_task(self, task):
#         self.tasks.append(task)
#
#     def remove_task(self, title):
#         self.tasks = [task for task in self.tasks if task.title != title]
#
#     def complete_task(self, title):
#         for task in self.tasks:
#             if task.title == title:
#                 task.mark_completed()
#
#     def show_tasks(self):
#         for task in self.tasks:
#             print(task)
#
# manager.add_task(task1)
# manager.add_task(task2)
# manager.complete_task("Домашка")
# manager.show_tasks()
#
#
# #2
# class Product:
#     def __init__(self, name, price, available=True):
#         self.name = name
#         self.price = price
#         self.available = available
#
#     def __str__(self):
#         return f"{self.name} - {self.price} грн"
#
#
# class Cart:
#     def __init__(self):
#         self.products = []
#
#     def add_product(self, product):
#         if product.available:
#             self.products.append(product)
#         else:
#             print("Товар недоступний")
#
#     def remove_product(self, product_name):
#         self.products = [p for p in self.products if p.name != product_name]
#
#     def total_price(self):
#         return sum(p.price for p in self.products)
#
#     def show_cart(self):
#         for product in self.products:
#             print(product)
#         print("Загальна сума:", self.total_price())
#
#
# cart = Cart()
# cart.add_product(p1)
# cart.add_product(p2)
# cart.show_cart()
#
#
# #3
# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance
#
#
# class Bank:
#     def transfer(self, a1, a2, money):
#         a1.balance -= money
#         a2.balance += money
#
#
# acc1 = BankAccount("Іван", 1000)
# acc2 = BankAccount("Марія", 500)
#
# bank = Bank()
# bank.transfer(acc1, acc2, 200)
#
# print(acc1.balance)
# print(acc2.balance)
#
#
#
# #4
# class Employee:
#     def __init__(self, name, position, salary):
#         self.name = name
#         self.position = position
#         self.salary = salary
#
#     def __str__(self):
#         return f"{self.name} ({self.position}) - {self.salary} грн"
#
#
# class Department:
#     def __init__(self, name):
#         self.name = name
#         self.employees = []
#
#     def add_salary(self, employee ):
#         self.solary.append(employee)
#
#
# dep.add_employee(emp1)
# dep.add_employee(emp2)
# dep.show_employees()

#homework 1
#1
name = input("Введіть ваше ім'я: ")
age = input("Введіть ваш вік: ")

print(f"Привіт {name}, тобі {age}!")


#2
age = int(input("Введіть ваш вік: "))

if age > 18:
    print("Вхід дозволено!")
else:
    print("Вхід заборонено!")




#3
import random

number = random.randint(1, 10)
attempts = 3
#3
while attempts > 0:
    guess = int(input("Вгадай число від 1 до 10: "))

    if guess == number:
        print("🎉 Ви вгадали!")
        break
    elif guess > number:
        print("Менше")
    else:
        print("Більше")

    attempts -= 1

if attempts == 0:
    print(f"😢 Ви програли. Загадане число було {number}")

#4
i = int(input("Введіть початкове число: "))
po = int(input("Введіть кінцеве число: "))

for num in range(i, po + 1):
    print(num)

#5
n = int(input("Введіть число n: "))

for num in range(n, 0, -1):
    if num % 2 == 0:
        print(num, end=" ")


#6
n = int(input("Введіть число: "))
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print(f"Факторіал числа {n} = {factorial}")

#7
score = int(input("Введіть кількість балів: "))

if score >= 90:
    print("Оцінка: Відмінно")
elif score >= 75:
    print("Оцінка: Добре")
elif score >= 60:
    print("Оцінка: Задовільно")
else:
    print("Оцінка: Незадовільно")



