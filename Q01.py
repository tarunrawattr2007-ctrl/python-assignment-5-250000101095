# Write a Python program to open an existing text file in read mode and display its contents.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())
