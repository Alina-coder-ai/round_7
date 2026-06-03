

def add_student_record():
    record = open("student.txt", "a")
    total_students = int(input("Enter the number of students: "))
    for _ in range(total_students):
        student_name = input("Enter student name: ")
        student_marks = float(input("Enter student marks: "))
        student_grade = input("Enter student grade: ")
        
        record.write(f"Name: {student_name} | Marks: {student_marks} | Grade: {student_grade}\n")
        
    record.close()

if __name__ == "__main__":
    add_student_record()  

