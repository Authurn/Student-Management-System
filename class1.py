from typing import Dict, Tuple

# ===================== DATA =====================
students: Dict[str, Dict] = {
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
        print(f"Student with id {sid} already exists.")
        return
    students[sid] = {
        'name': name,
        'age': age,
        'scores': [],
        'seat': seat,
        'courses': [],
        'graduated': False
    }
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

    print("Student updated successfully.")


def delete(sid: str):
    if student_exists(sid):
        del students[sid]
        print("Student deleted.")
    else:
        print("Student not found.")

# ===================== SCORES =====================


def add_score(sid: str, score: float):
    if not student_exists(sid):
        print("Student not found.")
        return
    if 0 <= score <= 100:
        students[sid]['scores'].append(score)
        print("Score added.")
    else:
        print("Score must be between 0 and 100.")


def remove_score(sid: str, index: int):
    if student_exists(sid):
        scores = students[sid]['scores']
        if 0 <= index < len(scores):
            removed = scores.pop(index)
            print(f"Score {removed} removed.")
        else:
            print("Invalid index.")

# ===================== COURSES =====================


def add_course(sid: str, course: str):
    if student_exists(sid):
        students[sid]['courses'].append(course)
        print("Course added.")
    else:
        print("Student not found.")


def remove_course(sid: str, index: int):
    if student_exists(sid):
        courses = students[sid]['courses']
        if 0 <= index < len(courses):
            removed = courses.pop(index)
            print(f"Course {removed} removed.")
        else:
            print("Invalid index.")

# ===================== MAIN =====================


def main():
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
            choice = int(input("Select option: ").strip())
        except ValueError:
            print("Invalid choice.")
            continue

        if choice == 1:
            sid = input("ID: ").strip()
            name = input("Name: ").strip()
            try:
                age = int(input("Age: "))
                row = int(input("Seat row: "))
                col = int(input("Seat number: "))
                create(sid, name, age, (row, col))
            except ValueError:
                print("Invalid numeric input.")

        elif choice == 2:
            read_student(input("ID: ").strip())

        elif choice == 3:
            sid = input("ID: ").strip()
            if not student_exists(sid):
                print("Student not found.")
                continue

            name = input("Name (blank to skip): ").strip() or None
            age = input("Age (blank to skip): ").strip()
            age = int(age) if age else None

            row = input("Seat row (blank to skip): ").strip()
            col = input("Seat number (blank to skip): ").strip()
            seat = (int(row), int(col)) if row and col else None

            grad = input("Graduated? y/n (blank to skip): ").strip().lower()
            graduated = True if grad == 'y' else False if grad == 'n' else None

            update(sid, name, age, seat, graduated)

        elif choice == 4:
            delete(input("ID: ").strip())

        elif choice == 5:
            sid = input("ID: ").strip()
            sub = input("a) add score  b) remove score: ").strip()
            if sub == 'a':
                try:
                    add_score(sid, float(input("Score: ")))
                except ValueError:
                    print("Invalid score.")
            elif sub == 'b':
                try:
                    remove_score(sid, int(input("Index: ")))
                except ValueError:
                    print("Invalid index.")

        elif choice == 6:
            sid = input("ID: ").strip()
            sub = input("a) add course  b) remove course: ").strip()
            if sub == 'a':
                add_course(sid, input("Course name: "))
            elif sub == 'b':
                try:
                    remove_course(sid, int(input("Index: ")))
                except ValueError:
                    print("Invalid index.")

        elif choice == 0:
            print("Goodbye 👋")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
