from week5_practice2 import Person

class Student(Person):
    def __init__(self, name, address, age, student_id):
        super().__init__(name, address, age)
        self.student_id = student_id
        self.courses = []
    def enrol_in_course(self, course_code):
        self.courses.append(course_code)
    def greet(self):
        print("Greetings from the student " + self.get_name())
student1 = Student("Alice", "123 Main St", 20, "S12345")
student1.greet()