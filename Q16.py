# Write a program to demonstrate the difference between write mode and append mode.

with open("write_append_demo.txt", "w", encoding="utf-8") as file:
    file.write("This is write mode.\n")
with open("write_append_demo.txt", "a", encoding="utf-8") as file:
    file.write("This is append mode.\n")
with open("write_append_demo.txt", "r", encoding="utf-8") as file:
    print(file.read())
