
def delete_student_record():
    name = input("Enter the name of the student record to delete: ")
    record = open("student.txt", "r")
    lines = record.readlines()
    record.close()

    record = open("student.txt", "w")
    for line in lines:
        if name not in line:
            record.write(line)
    record.close()
    print("Student record has been deleted.")
if __name__ == "__main__":
    delete_student_record()