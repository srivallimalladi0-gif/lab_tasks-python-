
class Student:
    college = "NRI University"

    def instance_method(self):
        print("Name: Sreevalli")

    @classmethod
    def class_method(cls):
        print("College:", cls.college)

    @staticmethod
    def static_method():
        print("Welcome to Python")

s1 = Student()
s1.instance_method()
Student.class_method()
Student.static_method()
