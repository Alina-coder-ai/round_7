
import menu
def view_student_record():
    record = open("student.txt", "r")
    print("Student Records:")
    for line in record:
        print(line)
    record.close()
if __name__ == "__main__":    view_student_record()