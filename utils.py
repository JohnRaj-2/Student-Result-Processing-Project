import sqlite3

def add_marks(student_id):
    subjects = ["Math", "Physics", "Chemistry", "English", "Computer"]
    
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    
    for subject in subjects:
        marks = int(input(f"Enter marks for {subject}: "))
        c.execute("INSERT INTO marks (student_id, subject, marks) VALUES (?, ?, ?)", (student_id, subject, marks))
    
    conn.commit()
    conn.close()
    print("Marks added successfully!")

def calculate_gpa(student_id):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    
    c.execute("SELECT marks FROM marks WHERE student_id=?", (student_id,))
    marks = [row[0] for row in c.fetchall()]
    
    conn.close()
    
    if not marks:
        return 0
    gpa = sum(marks)/len(marks)/20  # simple GPA out of 5
    return round(gpa, 2)

def compare_performance(student_id):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    
    # Fetch all students' GPAs
    c.execute("SELECT id, name FROM students")
    students = c.fetchall()
    
    comparison = []
    for s in students:
        c.execute("SELECT marks FROM marks WHERE student_id=?", (s[0],))
        marks = [row[0] for row in c.fetchall()]
        if marks:
            gpa = sum(marks)/len(marks)/20
            comparison.append((s[1], round(gpa,2)))
    
    conn.close()
    
    # Print table manually
    print("\nGPA Comparison:")
    print(f"{'Student':<20} {'GPA':<5}")
    print("-"*26)
    for name, gpa in comparison:
        print(f"{name:<20} {gpa:<5}")
