from db import init_db
from auth import signup, login
from utils import add_marks, calculate_gpa, compare_performance

def main_menu():
    init_db()
    
    while True:
        print("\n--- Student Result System ---")
        print("1. Signup")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ")
        
        if choice == "1":
            signup()
        elif choice == "2":
            user = login()
            if user:
                student_menu(user)
        elif choice == "3":
            break
        else:
            print("Invalid choice!")

def student_menu(user):
    while True:
        print(f"\n--- Welcome {user[1]} ---")
        print("1. Add Marks")
        print("2. Calculate GPA")
        print("3. Compare Performance")
        print("4. Logout")
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_marks(user[0])
        elif choice == "2":
            gpa = calculate_gpa(user[0])
            print(f"Your GPA is: {gpa}")
        elif choice == "3":
            compare_performance(user[0])
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main_menu()
