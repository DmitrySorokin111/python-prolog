import sqlite3
from pyswip import Prolog


def create_database():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            name TEXT,
            score INTEGER
        )
    """)

    cur.execute("DELETE FROM students")

    cur.executemany(
        "INSERT INTO students (name, score) VALUES (?, ?)",
        [
            ("Anna", 90),
            ("Boris", 56),
            ("Katya", 74),
            ("Oleg", 45),
            ("Maria", 88)
        ]
    )

    conn.commit()
    conn.close()


def load_students_from_db():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("SELECT name, score FROM students")
    rows = cur.fetchall()

    conn.close()
    return rows


def main():
    # 1. Создаём и заполняем БД
    create_database()

    # 2. Подключаем Prolog
    prolog = Prolog()
    prolog.consult("rules.pl")

    # 3. Загружаем данные из БД
    students = load_students_from_db()

    # 4. Добавляем их в Prolog как факты
    for name, score in students:
        fact = f"assertz(student('{name}', {score}))"
        list(prolog.query(fact))

    # 5. Получаем всех, кто сдал
    passed_students = list(prolog.query("passed(X)"))
    print("Сдали экзамен:")
    for item in passed_students:
        print(item["X"])

    print()

    # 6. Получаем отличников
    excellent_students = list(prolog.query("excellent(X)"))
    print("Отличники:")
    for item in excellent_students:
        print(item["X"])


if __name__ == "__main__":
    main()
