from typing import Dict, Tuple
import json
import os

DATA_FILE = "students.json"

# ===================== DATA =====================

students: Dict[str, Dict] = {}


# ===================== FILE HANDLING =====================

def load_data():
    global students
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            students = json.load(f)

            # convert seat lists back to tuples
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
            },
            "STU002": {
                'name': 'Maro',
                'age': 30,
                'scores': [83, 80, 82],
                'seat': (4, 12),
                'courses': ['Math', 'Physics', 'Chemistry'],
                'graduated': False
            },
            "STU003": {
                'name': 'Authurn',
                'age': 40,
                'scores': [87, 97, 79],
                'seat': (3, 11),
                'courses': ['Math', 'Physics', 'Chemistry'],
                'graduated': False
            }
        }
        save_data()


def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=4)


# ===================== HELPERS =====================

def avg(scores: list[float]) -> float:
    return round(sum(scores) / len(scores), 2) if scores else 0.0


def student_exists(sid: str) -> bool:
    return sid in students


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


def update(sid: str, name=None, age=None, seat=None, graduated=None):
    if not student_exists(sid):
        print("Student not found.")
        return

    s = students[sid]
    if name is not None:
        s['name'] = name
    if age is not None:
        s['age'] = age
    if seat is not None:
        s['seat'] = seat
    if graduated is not None:
        s['graduated'] = graduated

    save_data()
    print("Student updated successfully.")


def delete(sid: str):
    if student_exists(sid):
        del students[sid]
        save_data()
        print("Student deleted.")
    else:
        print("Student not found.")


# ===================== SCORES =====================

def add_score(sid: str, score: float):
    if not student_exists(sid):
        print("Student not found.")
        return

    students[sid]['scores'].append(score)
    save_data()
    print(f"Score {score} added.")


scores_input = input("Enter score(s) (comma-separated): ")

try:
    sid = input("Enter student ID: ")
    scores = [float(s.strip()) for s in scores_input.split(",")]
    for score in scores:
        add_score(sid, score)
except ValueError:
    print("Invalid score format. Use numbers only, e.g. 55,68,90")


def remove_score(sid: str, index: int):
    if not student_exists(sid):
        print("Student not found.")
        return

    scores = students[sid]['scores']
    if 0 <= index < len(scores):
        removed = scores.pop(index)
        save_data()
        print(f"Score {removed} removed.")
    else:
        print("Invalid index.")


# ===================== COURSES =====================

def add_course(sid: str, course: str):
    if student_exists(sid):
        students[sid]['courses'].append(course)
        save_data()
        print("Course added.")
    else:
        print("Student not found.")


def remove_course(sid: str, index: int):
    if not student_exists(sid):
        print("Student not found.")
        return

    courses = students[sid]['courses']
    if 0 <= index < len(courses):
        removed = courses.pop(index)
        save_data()
        print(f"Course {removed} removed.")
    else:
        print("Invalid index.")


# ===================== MAIN =====================

def main():
    load_data()

    while True:
        print("\n===== Student Management System =====")
        print("1. Create Student")
        print("2. Read Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Add/Remove Score")
        print("6. Add/Remove Course")
        print("0. Exit")

        try:
            choice = int(input("Select option: "))
        except ValueError:
            print("Invalid choice.")
            continue

        if choice == 1:
            try:
                sid = input("ID: ")
                name = input("Name: ")
                age = int(input("Age: "))
                row = int(input("Seat row: "))
                col = int(input("Seat number: "))
                create(sid, name, age, (row, col))
            except ValueError:
                print("Invalid input.")

        elif choice == 2:
            read_student(input("ID: "))

        elif choice == 3:
            sid = input("ID: ")
            name = input("Name (blank skip): ") or None
            age = input("Age (blank skip): ")
            age = int(age) if age else None

            row = input("Seat row (blank skip): ")
            col = input("Seat number (blank skip): ")
            seat = (int(row), int(col)) if row and col else None

            grad = input("Graduated? y/n (blank skip): ").lower()
            graduated = True if grad == 'y' else False if grad == 'n' else None

            update(sid, name, age, seat, graduated)

        elif choice == 4:
            delete(input("ID: "))

        elif choice == 5:
            sid = input("ID: ")
            sub = input("a) add  b) remove: ")
            if sub == 'a':
                add_score(sid, float(input("Score: ")))
            elif sub == 'b':
                remove_score(sid, int(input("Index: ")))

        elif choice == 6:
            sid = input("ID: ")
            sub = input("a) add  b) remove: ")
            if sub == 'a':
                add_course(sid, input("Course: "))
            elif sub == 'b':
                remove_course(sid, int(input("Index: ")))

        elif choice == 0:
            print("Goodbye 👋")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
