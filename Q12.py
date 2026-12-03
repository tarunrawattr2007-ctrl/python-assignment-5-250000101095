# Write a program to write five student names into a text file.

names = []
for i in range(5):
    names.append(input(f"Enter student name {i + 1}: "))
with open("students.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(names))
print("Names saved to students.txt")
