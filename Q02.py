# Write a program to read the entire contents of a file using the read() function.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
print(contents)
