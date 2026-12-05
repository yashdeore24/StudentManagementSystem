def welcome():
    print("Welcome to Student Management System")

def display_student():
    print("Student Name: Sumit")
    print("Course: Data Science")

def display_student_marks():
    print("Student Marks: 85, 90, 78")

def calculate_average():
    marks = [85, 90, 78]
    average = sum(marks) / len(marks)
    print(f"Average Marks: {average}")

if __name__ == "__main__":
    welcome()
    display_student()
    display_student_marks()
    calculate_average