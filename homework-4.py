#1
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Тварина видає звук")


class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        print(f"{self.name} каже: Гав!")


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        print(f"{self.name} каже: Мяу!")


#2
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_age(self):
        return self.age


class Driver(Person):
    def __init__(self, name, age, license_number):
        super().__init__(name, age)
        self.license_number = license_number


#3
class Transport:
    def __init__(self, speed):
        self.speed = speed

    def move(self):
        print(f"Рухається зі швидкістю {self.speed} км/год")


class Car(Transport):
    def __init__(self, speed):
        super().__init__(speed)


class Bicycle(Transport):
    def __init__(self, speed):
        super().__init__(speed)


#4
class Device:
    def turn_on(self):
        print("Пристрій увімкнено")

    def turn_off(self):
        print("Пристрій вимкнено")


class Phone(Device):
    pass


class Laptop(Device):
    pass


#5
class ProgrammingLanguage:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Це мова програмування {self.name}")


class PythonLang(ProgrammingLanguage):
    def __init__(self):
        super().__init__("Python")


class JavaLang(ProgrammingLanguage):
    def __init__(self):
        super().__init__("Java")