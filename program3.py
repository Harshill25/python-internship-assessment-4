class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_average(self):
        average = sum(self.marks) / len(self.marks)
        print("Student:", self.name)
        print("Average Marks:", average)


student = Student("Harshil", [80, 85, 90])
student.calculate_average()