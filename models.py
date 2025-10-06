import sqlite3

def add_student(name, email, password):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    try:
        c.execute("INSERT INTO students (name, email, password) VALUES (?, ?, ?)", (name, email, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def get_student_by_email(email):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    c.execute("SELECT * FROM students WHERE email=?", (email,))
    user = c.fetchone()
    conn.close()
    return user

def add_marks(student_id, subject, marks):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    c.execute("INSERT INTO marks (student_id, subject, marks) VALUES (?, ?, ?)", (student_id, subject, marks))
    conn.commit()
    conn.close()

def get_marks(student_id):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    c.execute("SELECT subject, marks FROM marks WHERE student_id=?", (student_id,))
    data = c.fetchall()
    conn.close()
    return data

def get_all_students():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    c.execute("SELECT id, name FROM students")
    students = c.fetchall()
    conn.close()
    return students
