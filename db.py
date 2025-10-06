import sqlite3

def init_db():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    
    # Create students table
    c.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    ''')

    # Create marks table
    c.execute('''
    CREATE TABLE IF NOT EXISTS marks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        subject TEXT,
        marks INTEGER,
        FOREIGN KEY(student_id) REFERENCES students(id)
    )
    ''')
    
    conn.commit()
    conn.close()
