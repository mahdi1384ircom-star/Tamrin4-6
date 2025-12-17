

# =================================================
# فصل چهارم – شرط‌ها و حلقه‌ها
# =================================================

# -------- شرط if --------
a = 33
b = 200
if b > a:
    print("b is greater than a")

# -------- شرط elif --------
a = 33
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")

# -------- شرط else --------
a = 200
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")
else:
    print("a is greater than b")

# -------- عملگرهای منطقی (and / or / not) --------
a = 200
b = 33
c = 500

if a > b and c > a:
    print("Both conditions are True")

if a > b or a > c:
    print("At least one condition is True")

if not a > b:
    print("a is NOT greater than b")

# -------- شرط تو در تو (Nested if) --------
x = 41
if x > 10:
    print("Above ten")
    if x > 20:
        print("and also above 20")
    else:
        print("but not above 20")

# -------- دستور match-case --------
day = 4
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case _:
        print("Other day")

# -------- حلقه while --------
i = 1
while i < 6:
    print(i)
    i += 1

# -------- حلقه while با break --------
i = 1
while i < 6:
    print(i)
    if i == 3:
        break
    i += 1

# -------- حلقه while با continue --------
i = 0
while i < 6:
    i += 1
    if i == 3:
        continue
    print(i)

# -------- while به همراه else --------
i = 1
while i < 6:
    print(i)
    i += 1
else:
    print("i is no longer less than 6")

# -------- حلقه for --------
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# -------- حلقه for با break --------
for fruit in fruits:
    if fruit == "banana":
        break
    print(fruit)


# =================================================
# فصل ششم – کلاس‌ها و اشیاء (OOP)
# =================================================

# -------- تعریف کلاس ساده --------
class MyClass:
    x = 5

p1 = MyClass()
print(p1.x)

# -------- کلاس با ویژگی‌ها (Attributes) --------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Emil", 36)
print(p1.name)
print(p1.age)

# -------- متدهای کلاس --------
class Person2:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello, my name is", self.name)

p2 = Person2("Emil")
p2.greet()

# -------- متد با پارامتر --------
class Calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

calc = Calculator()
print(calc.add(5, 3))
print(calc.multiply(4, 7))

# -------- وراثت (Inheritance) --------
class Vehicle:
    def move(self):
        print("Move!")

class Car(Vehicle):
    pass

class Boat(Vehicle):
    def move(self):
        print("Sail!")

class Plane(Vehicle):
    def move(self):
        print("Fly!")

for v in (Car(), Boat(), Plane()):
    v.move()

# -------- چندریختی (Polymorphism) --------
class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    def speak(self):
        print("Bark")

class Cat(Animal):
    def speak(self):
        print("Meow")

for animal in (Dog(), Cat()):
    animal.speak()

