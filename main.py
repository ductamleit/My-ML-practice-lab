# import pandas as pd

# df = pd.read_csv("sales.csv")

# print(df)

students = {
    "An": 8.5,
    "Binh": 6.5,
    "Cuong": 9.0,
    "Dung": 7.0
}

def print_students_info():
    print(students)
    count = len(students)
    sum_score = sum(score for score in students.values())
    avg_score = sum_score/count
    print(f"Average score is: {avg_score}")
    top_name = max(students, key=students.get)
    print(f"Top score is {students[top_name]} by {top_name}")

while True:
    while True:
        new_name = input("Add student name: ").strip()
        is_duplicated = False
        if not new_name:
            print("Name cannot be empty!")
            continue
        for student in students:
            if new_name.lower() == student.lower():
                is_duplicated = True
                break
        if is_duplicated:   
            print("Student already exist!")
            continue
        break

    while True:
        try:
            new_score = float(input("Input student score: "))
            if 0 <= new_score <= 10:
                students[new_name] = new_score
                break
            else:
                print("Invalid score")
        except ValueError:
            print("Please enter a valid number!")

    print_students_info()