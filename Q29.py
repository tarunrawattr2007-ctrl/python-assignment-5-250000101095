# Write a program to read a file from a specified file pointer position.

filename = input("Enter file name: ")
position = int(input("Enter character position: "))
with open(filename, "r", encoding="utf-8") as file:
    file.seek(position)
    print(file.read())
