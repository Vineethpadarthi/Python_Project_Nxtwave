import sys
from grade_manager import GradeManager

def print_menu():
    print("\n--- Grade Management System ---")
    print("1. Add Student")
    print("2. Update Scores")
    print("3. View Report")
    print("4. Delete Student")
    print("5. Save Data")
    print("6. Load Data")
    print("7. Exit")
    print("-------------------------------")

def main():
    gm = GradeManager()
    
    # Auto-load data on startup if available could be a feature, 
    # but the requirements listed explicit Save/Load options. 
    # I'll stick to manual load or maybe auto-load for convenience? 
    # Requirement: "Save/load student data to/from grades.json" - implies actions.
    # I'll rely on user action for explicit load as per menu.

    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            name = input("Enter student name: ").strip()
            if name:
                s_id = gm.add_student(name)
                print(f"Student added successfully. ID: {s_id}")
            else:
                print("Name cannot be empty.")

        elif choice == '2':
            s_id = input("Enter student ID: ").strip()
            student = gm.find_student(s_id)
            if student:
                subject = input("Enter subject name: ").strip()
                try:
                    score = float(input("Enter score (0-100): ").strip())
                    gm.update_scores(s_id, subject, score)
                    print("Score updated successfully.")
                except ValueError:
                    print("Invalid score. Please enter a number.")
            else:
                print("Student not found.")

        elif choice == '3':
            students = gm.view_report()
            if not students:
                print("No records found.")
            else:
                print(f"\n{'ID':<10} | {'Name':<20} | {'Average':<10} | {'Grade':<5}")
                print("-" * 55)
                for s in students:
                    avg = s.calculate_average()
                    grade = s.get_grade()
                    print(f"{s.id:<10} | {s.name:<20} | {avg:<10.2f} | {grade:<5}")
                    if s.subjects:
                        print(f"  Subjects: {s.subjects}")

        elif choice == '4':
            s_id = input("Enter student ID to delete: ").strip()
            if gm.delete_student(s_id):
                print("Student deleted successfully.")
            else:
                print("Student not found.")

        elif choice == '5':
            filename = input("Enter filename to save (default: grades.json): ").strip()
            if not filename:
                filename = "grades.json"
            gm.save_to_file(filename)
            print(f"Data saved to {filename}")

        elif choice == '6':
            filename = input("Enter filename to load (default: grades.json): ").strip()
            if not filename:
                filename = "grades.json"
            gm.load_from_file(filename)
            print(f"Data loaded from {filename}")

        elif choice == '7':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
