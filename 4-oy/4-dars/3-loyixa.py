from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name: str, salary: float) -> None:
        self.name = name
        self.salary = salary

    @abstractmethod
    def get_details(self) -> str:
        pass

    @abstractmethod
    def calculate_bonus(self) -> float:
        return 0.0


class Manager(Employee):
    def __init__(self, name: str, salary: float, department: str) -> None:
        super().__init__(name, salary)
        self.department = department

    def get_details(self) -> str:
        return f"Manager: {self.name}, Department: {self.department}, Salary: {self.salary}"

    def calculate_bonus(self) -> float:
        return self.salary * 0.10


class Developer(Employee):
    def __init__(self, name: str, salary: float, programming_language: str) -> None:
        super().__init__(name, salary)
        self.programming_language = programming_language

    def get_details(self) -> str:
        return f"Developer: {self.name}, Programming Language: {self.programming_language}, Salary: {self.salary}"

    def calculate_bonus(self) -> float:
        return self.salary * 0.05

manager = Manager("Ali", 120000, "Sales")
developer = Developer("Vali", 100000, "Python")

print(manager.get_details())
print(developer.get_details())

print(f"Manager uchun bonus: {manager.calculate_bonus():.0f} so'm 10%")
print(f"Developer uchun bonus: {developer.calculate_bonus():.0f} so'm 5%")