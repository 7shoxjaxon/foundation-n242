class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary
    def get_task(self):
        return "Umumiy vazifani bajaradi"
    def calculate_salary(self):
        return self.salary
class Worker(Employee):
    def get_task(self):
        return "Umumiy ishlab chiqarish ishlarini bajaradi"
class Programmer(Employee):
    def get_task(self):
        return "Kod yozadi va dastur yaratadi"

    def calculate_salary(self):
        bonus = self.salary * 20 / 100
        return self.salary + bonus

class Accountant(Employee):
    def get_task(self):
        return "Hisob-kitob va moliyani yuritadi"

    def calculate_salary(self):
        mukofot = self.salary * 15 / 100
        return self.salary + mukofot

# Klassdan foydalanish

ishchi = Worker("Ali", 3_000_000)
print(ishchi.get_task())
# Umumiy ishlab chiqarish ishlarini bajaradi

print(ishchi.calculate_salary())
# 3000000

dasturchi = Programmer("Bekzod", 10_000_000)
print(dasturchi.get_task())
# Kod yozadi va dastur yaratadi

print(dasturchi.calculate_salary())
# 12000000

buxgalter = Accountant("Malika", 8_000_000)
print(buxgalter.get_task())
# Hisob-kitob va moliyani yuritadi

print(buxgalter.calculate_salary())
# 9200000