import json
from json import JSONDecodeError
students = []
try:
    with open("students.json" , "r") as file:
        students = json.load(file)
except FileNotFoundError:
    print("No saved data found. Starting fresh!")
except JSONDecodeError:
    print("Saved data is invalid. Starting fresh!")
while True:
    print("===== STUDENT MANAGER =====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Show Average")
    print("6. Save & Exit")
    choose = input("choose an option:")

    if choose == "1":
        print("Add student selected!")
        name = input("Enter student name:").strip()
        while True:
            try:
                age = int(input("Enter student age:"))
                if age < 6 or age > 19:
                    print("Invalid age! Age must be between 6 and 19.")
                else:
                    break
            except ValueError:
                print("Invalid age! Please enter a number.")
        while True:
            try: 
                grade = int(input("Enter student grade:"))
                if grade < 0 or grade > 20 :
                    print("Invalid grade! Grade must be between 0 and 20.")
                else:
                    break
            except ValueError:
                print("Invalid grade! Please enter a number.")
        student = {
                "name" : name,
                "age" : age,
                "grade" : grade
        }
        students.append(student)
    elif choose == "2":
        print("show students selected")
        if not students:
            print("No students found!")
        else:
            for number , student in enumerate(students , start=1):
                print(f"{number} . name: {student['name']}\nage: {student['age']}\ngrade: {student['grade']}")
    elif choose == "3":
        print("Search Student selected")
        search_students = input("please enter student name:")
        found = False
        for st in students:
            if search_students == st["name"]:
                print(st)
                found = True
        if found == False:
            print("student not found!!")
    elif choose == "4":
        print("4. Delete Student selected")
        if not students:
            print("No students found!")
        else:
            for number , student in enumerate(students , start=1):
                print(f"{number} . name: {student['name']}\nage: {student['age']}\ngrade: {student['grade']}")
            try:
                delete_number = int(input("Enter your delete number:"))
                if 1 <= delete_number <= len(students):
                    students.pop(delete_number - 1)
                    print("student deleted successfully!")
                else :
                    print("Invalid student number!")   
            except ValueError:
                print("please enter a number")
    elif choose == "5":
        print("Show Average selected")
        if not students:
            print("no student found")
        else:
            total = 0
            for stu in students:
                total+= stu["grade"]
            average = total / len(students)
            print(f"Average grade:{average}")
    elif choose == "6":
        print("Save & Exit selected")
        with open("students.json" , "w") as file:
            json.dump(students , file , indent=4)
        break
    else:
        print("Invalid choice! Please choose between 1 and 6.")