class Person:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no


class Student(Person):
    def __init__(self, name, roll_no, marks):
        super().__init__(name, roll_no)
        self.marks = marks  # dictionary of subject marks
    
    def calculate_result(self):
        try:
            for subject, mark in self.marks.items():
                if mark < 0 or mark > 100:
                    raise ValueError(f"Invalid mark in {subject}: {mark}. Must be 0-100.")
            
            total = sum(self.marks.values())
            percentage = total / len(self.marks)
            
            if percentage >= 90:
                grade = "A+"
            elif percentage >= 75:
                grade = "A"
            elif percentage >= 60:
                grade = "B"
            elif percentage >= 45:
                grade = "C"
            else:
                grade = "Fail"

            return total, percentage, grade
        
        except ValueError as e:
            print("Error:", e)
            return None, None, None

    def display_result(self):
        total, percentage, grade = self.calculate_result()
        if total is not None:
            print("\n------ Student Result ------")
            print("Name:", self.name)
            print("Roll No:", self.roll_no)
            print("Marks:", self.marks)
            print("Total:", total)
            print(f"Percentage: {percentage:.2f}%")
            print("Grade:", grade)

            # ✅ Save data to CSV
            save_data(self.name, self.roll_no, self.marks, total, round(percentage, 2), grade)
            print("\n✅ Student data saved successfully to student_records.csv")

import csv

def save_data(name, roll, marks, total, percentage, grade):
    with open("student_records.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, roll, marks["Math"], marks["Science"], marks["English"], total, percentage, grade])


# ------------------ Test the system ------------------

try:
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    subjects = ["Math", "Science", "English"]
    marks = {}

    for subject in subjects:
        marks[subject] = int(input(f"Enter marks in {subject} (0-100): "))

    student = Student(name, roll, marks)
    student.display_result()

except Exception as e:
    print("Invalid Input! Error:", e)

