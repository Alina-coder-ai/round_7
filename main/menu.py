
import search
import student_record

import view
import delete

def main_menu():
    while True:
        print("1. Add Student Record")
        print("2. View Student Record")
        print("3. Search Student Record")
        print("4. Delete Student Record")
        print("5. Exit")

        choice = input("Enter your choice: ")
        
        if choice == '1':
            student_record.add_student_record()
        elif choice == '2':
            view.view_student_record()
        elif choice == '3':
            search.search_student_record()
        elif choice == '4':
            delete.delete_student_record()
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()