student_name = "Jane Smith"  
student_id = 100234  
grades = [85.5, 92.0, 78.5, 88.0, 95.5] 

student_info = {
    "name": student_name,
    "id": student_id,
    "grades": grades
}

def calculate_average(grades_list):
    total = 0.0 
    count = 0     
    for grade in grades_list:
        total += grade  
        count += 1 
    average = total / count
    return average

def assign_letter_grade(average_grade):
    if average_grade >= 90:
        return 'A'
    elif average_grade >= 80:
        return 'B'
    elif average_grade >= 70:
        return 'C'
    elif average_grade >= 60:
        return 'D'
    else:
        return 'F'

average_grade = calculate_average(student_info["grades"])
letter_grade = assign_letter_grade(average_grade)

print("Student Grade Report")
print("--------------------")
print(f"Student Name: {student_info['name']}")
print(f"Student ID: {student_info['id']}")
print(f"Grades: {student_info['grades']}")
print(f"Average Grade: {average_grade:.2f}") 
print(f"Letter Grade: {letter_grade}")