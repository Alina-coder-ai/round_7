

def search_student_record():
    search_name = input("Enter the name of the student to search: ")
    record = open("student.txt", "r")
    found = False
    for line in record:
        if search_name in line:
            print("Student Record Found:")
            print(line)
            found = True
            break
    if not found:
        print("Student Record Not Found.")
    record.close()
if __name__ == "__main__":    search_student_record()