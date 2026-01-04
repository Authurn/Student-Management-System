from typing import Dict, Tuple, List
import json
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

DATA_FILE = "students.json"

# ===================== DATA =====================

students: Dict[str, Dict] = {}

# ===================== FILE HANDLING =====================


def load_data():
    global students
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            students = json.load(f)

            # Convert seat lists back to tuples
            for s in students.values():
                if "seat" in s:
                    s["seat"] = tuple(s["seat"])
    else:
        students = {
            "STU001": {
                'name': 'Harry',
                'age': 22,
                'scores': [85, 90, 78],
                'seat': (5, 10),
                'courses': ['Math', 'Physics', 'Chemistry'],
                'graduated': False
            }
        }
        save_data()


def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=4)

# ===================== HELPERS =====================


def student_exists(sid: str) -> bool:
    return sid in students


def avg(scores: List[float]) -> float:
    return round(sum(scores) / len(scores), 2) if scores else 0.0


def format_student(sid: str) -> str:
    s = students[sid]
    return (
        f"\nID: {sid}\n"
        f"Name: {s['name']}\n"
        f"Age: {s['age']}\n"
        f"Scores: {s['scores']} (Avg: {avg(s['scores'])})\n"
        f"Seat: {s['seat']}\n"
        f"Courses: {s['courses']}\n"
        f"Graduated: {s['graduated']}"
    )

# ===================== SCORE FUNCTIONS =====================


def add_scores(sid: str):
    while True:
        try:
            score = float(input("Enter score (or -1 to stop): "))
            if score == -1:
                break
            students[sid]['scores'].append(score)
            save_data()
        except ValueError:
            print("Invalid number.")


def remove_score(sid: str, score: float):
    try:
        students[sid]['scores'].remove(score)
        save_data()
        print(f"Removed score: {score}")
    except ValueError:
        print("Score not found.")

# ===================== COURSE FUNCTIONS =====================


def add_courses(sid: str):
    while True:
        course = input("Enter course name (or 'q' to stop): ").strip()
        if course.lower() == 'q':
            break
        students[sid]['courses'].append(course)
        save_data()


def remove_course(sid: str, index: int):
    try:
        removed = students[sid]['courses'].pop(index)
        save_data()
        print(f"Removed course: {removed}")
    except IndexError:
        print("Invalid index.")

# ===================== CRUD =====================


def create(sid: str, name: str, age: int, seat: Tuple[int, int]):
    if student_exists(sid):
        print("Student already exists.")
        return
    students[sid] = {
        'name': name,
        'age': age,
        'scores': [],
        'seat': seat,
        'courses': [],
        'graduated': False
    }
    save_data()
    print("Student created successfully.")


def read_student(sid: str):
    if student_exists(sid):
        print(format_student(sid))
    else:
        print("Student not found.")


def update_student(sid: str):
    if not student_exists(sid):
        print("Student not found.")
        return

    s = students[sid]

    name = input(f"Name ({s['name']}): ").strip()
    age = input(f"Age ({s['age']}): ").strip()
    graduated = input("Graduated? (y/n): ").lower()

    if name:
        s['name'] = name
    if age.isdigit():
        s['age'] = int(age)
    if graduated in ('y', 'n'):
        s['graduated'] = graduated == 'y'

    save_data()
    print("Student updated successfully.")


def delete_student(sid: str):
    if student_exists(sid):
        del students[sid]
        save_data()
        print("Student deleted.")
    else:
        print("Student not found.")

# ===================== PDF EXPORT =====================


def export_to_pdf(filename="students.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    x = 1 * inch
    y = height - 1 * inch
    c.setFont("Helvetica", 11)

    for sid, s in students.items():
        text = c.beginText(x, y)
        text.textLine(f"ID: {sid}")
        text.textLine(f"Name: {s['name']}")
        text.textLine(f"Age: {s['age']}")
        text.textLine(f"Scores: {s['scores']} (Avg: {avg(s['scores'])})")
        text.textLine(f"Seat: {s['seat']}")
        text.textLine(f"Courses: {', '.join(s['courses'])}")
        text.textLine(f"Graduated: {s['graduated']}")
        text.textLine("-" * 40)

        c.drawText(text)
        y -= 200

        if y < 1 * inch:
            c.showPage()
            c.setFont("Helvetica", 11)
            y = height - 1 * inch

    c.save()
    print(f"PDF exported successfully: {filename}")

# ===================== MAIN MENU =====================


def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Create Student")
        print("2. Read Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Add/Remove Scores")
        print("6. Add/Remove Courses")
        print("7. Export to PDF")
        print("0. Exit")

        try:
            choice = int(input("Select option: "))
        except ValueError:
            print("Invalid choice.")
            continue

        if choice == 0:
            print("Goodbye!")
            break

        if choice == 7:
            export_to_pdf()
            continue

        sid = input("Student ID: ").strip()

        if choice == 1:
            name = input("Name: ")
            age = int(input("Age: "))
            seat = (int(input("Seat Row: ")), int(input("Seat No: ")))
            create(sid, name, age, seat)

        elif choice == 2:
            read_student(sid)

        elif choice == 3:
            update_student(sid)

        elif choice == 4:
            delete_student(sid)

        elif choice == 5:
            if not student_exists(sid):
                print("Student not found.")
                continue
            sub = input("a) add scores b) remove score: ")
            if sub == 'a':
                add_scores(sid)
            elif sub == 'b':
                remove_score(sid, float(input("Score to remove: ")))

        elif choice == 6:
            if not student_exists(sid):
                print("Student not found.")
                continue
            sub = input("a) add courses b) remove course: ")
            if sub == 'a':
                add_courses(sid)
            elif sub == 'b':
                remove_course(sid, int(input("Index to remove: ")))

        else:
            print("Invalid option.")

# ===================== START =====================


if __name__ == "__main__":
    load_data()
    main()
