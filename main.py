# 2-misol
class Car:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        self.__price = new_price


c1 = Car("BMW", 45000)

res = c1.price
print(f"eski narx: {res}")


c1.price = 74000
print(f"yangi narx: {c1.price}")


# 3-misol
class Phone:
    def __init__(self, model, battery):
        self.model = model
        self.__battery = battery

    @property
    def battery(self):
        return self.__battery

    @battery.setter
    def battery(self, new_battery):
        self.__battery = new_battery

p1 = Phone("IPhone 15", 90)

res = p1.battery
print(f"oldingi battery: {res}")

p1.battery = 45
print(f"hozirgi battery: {p1.battery}")


# 4-misol
class Teacher:
    def __init__(self, fullname, salary):
        self.fullname = fullname
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, new_salary):
        self.__salary = new_salary

t1 = Teacher("Karimov Aziz", 500)

res = t1.salary
print(f"eski narx: {res}")

t1.salary = 425
print(f"yangi narx: {t1.salary}")


# 5-misol
class Laptop:
    def __init__(self, brand, ram):
        self.brand = brand
        self.__ram = ram

    @property
    def ram(self):
        return self.__ram

    @ram.setter
    def ram(self, new_ram):
        self.__ram = new_ram

l1 = Laptop("HP", 8)

res = l1.ram
print(f"eski ram: {res}")

l1.ram = 12
print(f"yangi ram: {l1.ram}")


# 6-misol
class  User:
    def __init__(self, username, password):
        self.username = username
        self.__password = password

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, new_password):
        self.__password = new_password

u1 = User("Aziz", 12345678)

res = u1.password
print(f"eski parol: {res}")

u1.password = 87654321
print(f"yangi parol: {u1.password}")

# 7-misol
class University:
    def __init__(self, name, students_count):
        self.name = name
        self.__student_count = students_count

    @property
    def student_count(self):
        return self.__student_count

    @student_count.setter
    def student_count(self, new_count):
        self.__student_count = new_count

u1 = University('TATU', 12000)

res = u1.student_count
print(res)

u1.student_count = 13500
print(u1.student_count)
