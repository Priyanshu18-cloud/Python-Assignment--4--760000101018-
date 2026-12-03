def calculate_total(marks):
    return sum(marks)

def calculate_percentage(marks, max_per_subject=100):
    if not marks:
        return 0.0
    return (sum(marks) / (len(marks) * max_per_subject)) * 100

student_marks = [85, 90, 78, 88, 92]
print("Total:", calculate_total(student_marks))
print("Percentage:", f"{calculate_percentage(student_marks):.2f}%")
