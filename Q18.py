# Write a program to write student details such as name, roll number and marks into a file.

name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")
with open("student_details.txt", "w", encoding="utf-8") as file:
    file.write(f"Name: {name}\nRoll number: {roll}\nMarks: {marks}\n")
print("Student details saved.")
