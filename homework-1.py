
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
