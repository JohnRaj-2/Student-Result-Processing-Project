from db import init_db
import sqlite3, hashlib
import random

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def add_fake_students_with_marks():
    students = [
        ("Alice", "alice@gmail.com", "123"),
        ("Bob", "bob@gmail.com", "123"),
        ("Charlie", "charlie@gmail.com", "123")
    ]
    
    subjects = ["Math", "Physics", "Chemistry", "English", "Computer"]
    
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    
    for name, email, pwd in students:
        try:
            c.execute("INSERT INTO students (name, email, password) VALUES (?, ?, ?)", 
                      (name, email, hash_password(pwd)))
            student_id = c.lastrowid
            
            # Add random marks for each subject
            for subject in subjects:
                marks = random.randint(50, 100)  # random marks between 50 and 100
                c.execute("INSERT INTO marks (student_id, subject, marks) VALUES (?, ?, ?)", 
                          (student_id, subject, marks))
        except sqlite3.IntegrityError:
            # skip if student already exists
            pass
    
    conn.commit()
    conn.close()
    print("Fake students with marks added!")

if __name__ == "__main__":
    init_db()
    add_fake_students_with_marks()
