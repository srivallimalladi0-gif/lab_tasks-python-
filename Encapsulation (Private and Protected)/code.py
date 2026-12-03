
class Student:
    def __init__(self):
        self._age = 17
        self.__marks = 95

    def display(self):
        print("Age:", self._age)
        print("Marks:", self.__marks)

s1 = Student()
s1.display()
