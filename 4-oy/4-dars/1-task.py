class Student:
    def __init__(self, first_name: str, last_name: str, age: int, student_id: int, course):
        self.__first_name = first_name
        self.__last_name = last_name
        self.__age = age
        self.__student_id = student_id
        self.__course = course
    def get_full_name(self):
        return f"{self.__first_name} {self.__last_name}"
    def get_age(self):
        return f"{self.__age}"
    def get_student_id(self):
        return f"{self.__student_id}"
    def get_course(self):
        return f"{self.__course}"
    def set_age(self, age: int):
        if 18 <= age <= 30:
            self.__age = age

    def set_full_name(self, first_name, last_name):
        self.__first_name = first_name
        self.__last_name = last_name

    def increase_course(self):
        if self.__course < 4:
            self.__course += 1

    def update_student_id(self, new_id):
        self.__student_id = new_id


student = Student("Axror", "Axmedov", 18, 1, 1)

student.set_age(19)
student.set_full_name("Sardor", "Yangiboyev")
student.increase_course()
student.update_student_id(2)

print(student.get_full_name())  
print(student.get_age())         
print(student.get_student_id()) 
print(student.get_course())      
