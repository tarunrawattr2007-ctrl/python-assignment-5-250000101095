# Write a program to read only the first 10 characters from a file.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read(10))
