class student:
    def __init__(self, name, age, phone_n):
        self.name = name
        self.age = age
        self.phone_n = phone_n
    def students_info(self):
        return f"Ismi: {self.name}\nYoshi: {self.age}\nTelefon raqami: {self.phone_n}"

student1 = student("Axror", 18, "+998919117576")
student2 = student("Bobur", 18, "+998920434708")
student3 = student("Sardor", 17, "+998919161608")

print(student1.students_info())
print("")
print(student2.students_info())
print("")
print(student3.students_info())