
class Student:
    def __init__(self, name, room_no, fee, room_type):
        self.name = name
        self.room_no = room_no
        self.fee = fee
        self.room_type = room_type

    def display_details(self):
        print("Student Name:", self.name)
        print("Room Number:", self.room_no)
        print("Room Type:", self.room_type)
        print("Hostel Fee:", self.fee)
        print("----------------------")


class Hostel:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_allocation(self):
        for student in self.students:
            student.display_details()


h = Hostel()

s1 = Student("Rahul", 101, 8000, "Single")
s2 = Student("Amit", 102, 5000, "Double")
s3 = Student("Rohan", 103, 3500, "Triple")

h.add_student(s1)
h.add_student(s2)
h.add_student(s3)

h.display_allocation()
