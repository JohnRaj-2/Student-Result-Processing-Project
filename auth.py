import sqlite3, hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def signup():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = hash_password(input("Enter password: "))
    
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    
    try:
        c.execute("INSERT INTO students (name, email, password) VALUES (?, ?, ?)", (name, email, password))
        conn.commit()
        print("Signup successful!")
    except sqlite3.IntegrityError:
        print("Email already exists.")
    finally:
        conn.close()

def login():
    email = input("Enter your email: ")
    password = hash_password(input("Enter password: "))
    
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    
    c.execute("SELECT * FROM students WHERE email=? AND password=?", (email, password))
    user = c.fetchone()
    
    conn.close()
    
    if user:
        print(f"Welcome {user[1]}!")
        return user
    else:
        print("Invalid credentials!")
        return None
