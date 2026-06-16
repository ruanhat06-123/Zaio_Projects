import json

# === THUTO HIGH SCHOOL — GRADE BOOK SYSTEM ===

# Auto-calculate and update average for a student
def auto_update_average(student):
    subjects = {k: v for k, v in student['grades'].items() if k != 'Average'}
    if subjects:
        student['grades']['Average'] = round(sum(subjects.values()) / len(subjects), 1)
    else:
        student['grades']['Average'] = 0

# Add or update a subject grade
def add_grade(student, subject, mark):
    student['grades'][subject] = mark
    auto_update_average(student)

# Convert average to grade letter
def get_grade_letter(average):
    if average >= 80:
        return 'A'
    elif average >= 70:
        return 'B'
    elif average >= 60:
        return 'C'
    elif average >= 50:
        return 'D'
    else:
        return 'F'

# Generate formatted class report in table format
def generate_report(students):
    # Recalculate averages for all students before printing
    for student in students:
        auto_update_average(student)

    print("\n=== THUTO HIGH — CLASS REPORT ===")
    # Table header with f-string and fixed widths
    header = f"{'Rank':<5} {'Name':<15} {'Maths':<8} {'Science':<8} {'English':<8} {'Average':<8} {'Grade':<6}"
    print(header)
    print("-" * len(header))

    # Sort students by average (descending)
    ranked = sorted(students, key=lambda s: s['grades']['Average'], reverse=True)

    # Table rows with f-string formatting
    for i, student in enumerate(ranked, start=1):
        avg = student['grades']['Average']
        grade_letter = get_grade_letter(avg)
        maths = student['grades'].get('Maths', '-')
        science = student['grades'].get('Science', '-')
        english = student['grades'].get('English', '-')
        row = f"{i:<10} {student['name']:<20} {maths:<15} {science:<15} {english:<15} {avg:<15} {grade_letter:<6}"
        print(row)




# Find top student
def find_top_student(students):
    for student in students:
        auto_update_average(student)
    if not students:
        return None
    top = max(students, key=lambda s: s['grades']['Average'])
    return top['name']

# Bonus: Class average per subject
def subject_averages(students):
    for student in students:
        auto_update_average(student)
    if not students:
        return {}
    subjects = {}
    for student in students:
        for subject, mark in student['grades'].items():
            if subject != 'Average':
                subjects.setdefault(subject, []).append(mark)
    averages = {sub: round(sum(marks)/len(marks), 1) for sub, marks in subjects.items()}
    hardest = min(averages, key=averages.get)
    print("\n=== SUBJECT AVERAGES ===")
    for sub, avg in averages.items():
        print(f"{sub}: {avg}")
    print(f"Hardest subject: {hardest} ({averages[hardest]})")

# === FILE HANDLING ===
def save_students(students, filename="students.txt"):
    with open(filename, "w") as f:
        json.dump(students, f)

def load_students(filename="students.txt"):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# === MENU SYSTEM ===
students = load_students()

while True:
    print("\nMenu:")
    print("1. Add student")
    print("2. Record grade")
    print("3. View report")
    print("4. Find top student")
    print("5. Subject averages (bonus)")
    print("6. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        name = input("Enter student name: ")
        sid = input("Enter student ID: ")
        students.append({
            'name': name,
            'id': sid,
            'grades': {'Maths': 0, 'Science': 0, 'English': 0, 'Average': 0}
        })
        save_students(students)
    
    elif choice == "2":
        sid = input("Enter student ID: ")
        student = next((s for s in students if s['id'] == sid), None)
        if student:
            print("Select subject: Maths / Science / English")
            subject = input("Enter subject: ")
            if subject in ['Maths', 'Science', 'English']:
                mark = int(input("Enter mark: "))
                add_grade(student, subject, mark)
                save_students(students)
            else:
                print("Invalid subject.")
        else:
            print("Student not found.")
    
    elif choice == "3":
        generate_report(students)
    
    elif choice == "4":
        top = find_top_student(students)
        print("Top student:", top)
    
    elif choice == "5":
        subject_averages(students)
    
    elif choice == "6":
        print("Exiting program...")
        save_students(students)
        break
    
    else:
        print("Invalid choice, try again.")
