import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3, hashlib, random

# ========== Database Setup ==========
def init_db():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS students(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT UNIQUE,
                    password TEXT
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS marks(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER,
                    subject TEXT,
                    marks INTEGER,
                    FOREIGN KEY(student_id) REFERENCES students(id)
                )''')
    conn.commit()
    conn.close()

# ========== Helper functions ==========
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def get_connection():
    return sqlite3.connect("students.db")

# ========== Signup ==========
def signup():
    name = name_entry.get()
    email = email_entry.get()
    password = hash_password(password_entry.get())

    if not name or not email or not password_entry.get():
        messagebox.showerror("Error", "All fields are required!")
        return

    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO students(name, email, password) VALUES (?, ?, ?)", (name, email, password))
        conn.commit()
        messagebox.showinfo("Success", "Signup successful! You can now login.")
        signup_window.destroy()
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Email already exists.")
    finally:
        conn.close()

# ========== Login ==========
def login():
    email = login_email.get()
    password = hash_password(login_password.get())

    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM students WHERE email=? AND password=?", (email, password))
    user = c.fetchone()
    conn.close()

    if user:
        messagebox.showinfo("Welcome", f"Welcome {user[1]}!")
        login_window.destroy()
        open_dashboard(user)
    else:
        messagebox.showerror("Error", "Invalid credentials!")

# ========== Add Marks ==========
def add_marks_window(user):
    win = tk.Toplevel(root)
    win.title("Add Marks")

    tk.Label(win, text="Enter marks for subjects (out of 100):", font=("Arial", 12)).pack(pady=10)
    subjects = ["Math", "Physics", "Chemistry", "English", "Computer"]
    entries = {}

    for sub in subjects:
        frame = tk.Frame(win)
        frame.pack(pady=5)
        tk.Label(frame, text=sub, width=15, anchor="w").pack(side=tk.LEFT)
        entry = tk.Entry(frame, width=10)
        entry.pack(side=tk.LEFT)
        entries[sub] = entry

    def save_marks():
        conn = get_connection()
        c = conn.cursor()
        for subject, entry in entries.items():
            try:
                marks = int(entry.get())
                if 0 <= marks <= 100:
                    c.execute("INSERT INTO marks(student_id, subject, marks) VALUES (?, ?, ?)",
                              (user[0], subject, marks))
                else:
                    messagebox.showerror("Error", "Marks must be between 0 and 100")
                    return
            except ValueError:
                messagebox.showerror("Error", "Please enter valid marks")
                return
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Marks added successfully!")
        win.destroy()

    tk.Button(win, text="Save Marks", command=save_marks, bg="green", fg="white").pack(pady=10)

# ========== Calculate GPA ==========
def calculate_gpa(student_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT marks FROM marks WHERE student_id=?", (student_id,))
    data = [r[0] for r in c.fetchall()]
    conn.close()

    if not data:
        return 0.0
    gpa = sum(data) / len(data) / 20  # GPA out of 5
    return round(gpa, 2)

# ========== Compare Performance ==========
def compare_performance_window():
    win = tk.Toplevel(root)
    win.title("Compare Performance")
    win.geometry("400x300")

    tree = ttk.Treeview(win, columns=("Student", "GPA"), show="headings")
    tree.heading("Student", text="Student")
    tree.heading("GPA", text="GPA")
    tree.pack(expand=True, fill="both", padx=10, pady=10)

    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, name FROM students")
    students = c.fetchall()
    conn.close()

    for s in students:
        gpa = calculate_gpa(s[0])
        tree.insert("", "end", values=(s[1], gpa))

# ========== Dashboard ==========
def open_dashboard(user):
    dash = tk.Toplevel(root)
    dash.title("Student Dashboard")
    dash.geometry("400x300")

    tk.Label(dash, text=f"Welcome, {user[1]}", font=("Arial", 16, "bold")).pack(pady=20)
    tk.Button(dash, text="Add Marks", width=20, command=lambda: add_marks_window(user)).pack(pady=5)
    tk.Button(dash, text="Calculate GPA", width=20,
              command=lambda: messagebox.showinfo("GPA", f"Your GPA: {calculate_gpa(user[0])}")).pack(pady=5)
    tk.Button(dash, text="Compare Performance", width=20, command=compare_performance_window).pack(pady=5)

# ========== Fake Data ==========
def add_fake_data():
    conn = get_connection()
    c = conn.cursor()
    subjects = ["Math", "Physics", "Chemistry", "English", "Computer"]

    fake_students = [
        ("Alice", "alice@gmail.com", hash_password("123")),
        ("Bob", "bob@gmail.com", hash_password("123")),
        ("Charlie", "charlie@gmail.com", hash_password("123")),
    ]

    for name, email, pwd in fake_students:
        try:
            c.execute("INSERT INTO students(name, email, password) VALUES (?, ?, ?)", (name, email, pwd))
            student_id = c.lastrowid
            for subject in subjects:
                marks = random.randint(50, 100)
                c.execute("INSERT INTO marks(student_id, subject, marks) VALUES (?, ?, ?)",
                          (student_id, subject, marks))
        except sqlite3.IntegrityError:
            pass

    conn.commit()
    conn.close()
    messagebox.showinfo("Success", "Fake data added successfully!")

# ========== Login Window ==========
def show_login():
    global login_window, login_email, login_password
    login_window = tk.Toplevel(root)
    login_window.title("Login")

    tk.Label(login_window, text="Email").pack()
    login_email = tk.Entry(login_window)
    login_email.pack()

    tk.Label(login_window, text="Password").pack()
    login_password = tk.Entry(login_window, show="*")
    login_password.pack()

    tk.Button(login_window, text="Login", command=login).pack(pady=5)

# ========== Signup Window ==========
def show_signup():
    global signup_window, name_entry, email_entry, password_entry
    signup_window = tk.Toplevel(root)
    signup_window.title("Signup")

    tk.Label(signup_window, text="Name").pack()
    name_entry = tk.Entry(signup_window)
    name_entry.pack()

    tk.Label(signup_window, text="Email").pack()
    email_entry = tk.Entry(signup_window)
    email_entry.pack()

    tk.Label(signup_window, text="Password").pack()
    password_entry = tk.Entry(signup_window, show="*")
    password_entry.pack()

    tk.Button(signup_window, text="Signup", command=signup).pack(pady=5)

# ========== Main Window ==========
root = tk.Tk()
root.title("Student Result System")
root.geometry("350x300")

init_db()

tk.Label(root, text="🎓 Student Result System", font=("Arial", 16, "bold")).pack(pady=20)
tk.Button(root, text="Login", width=20, command=show_login).pack(pady=5)
tk.Button(root, text="Signup", width=20, command=show_signup).pack(pady=5)
tk.Button(root, text="Add Fake Data", width=20, command=add_fake_data).pack(pady=5)
tk.Button(root, text="Exit", width=20, command=root.destroy).pack(pady=20)

root.mainloop()
