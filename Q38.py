# Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

source = input("Enter source file: ")
destination = input("Enter destination file: ")
with open(source, "r", encoding="utf-8") as file:
    contents = file.read()
with open(destination, "w", encoding="utf-8") as file:
    file.write(contents.upper())
print("Uppercase content saved to", destination)
