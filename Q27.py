# Write a program to display the current file pointer position using tell().

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print("Current pointer position:", file.tell())
    file.read(5)
    print("Position after reading 5 characters:", file.tell())
