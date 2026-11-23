class Student:
    def __init__(self, name: str, age: int, grade: float):
        self.name = name
        self.age = age
        self.__grade = grade

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade: float):
        self.__grade = grade


student = Student("Alex", 19, 72)
print(f"Initial grade: {student.get_grade()}")
student.set_grade(85)
print(f"Updated grade: {student.get_grade()}")
