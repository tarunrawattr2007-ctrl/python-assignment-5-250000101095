# Write a program to copy the contents of one text file into another file.

source = input("Enter source file: ")
destination = input("Enter destination file: ")
with open(source, "r", encoding="utf-8") as src:
    contents = src.read()
with open(destination, "w", encoding="utf-8") as dst:
    dst.write(contents)
print("File copied successfully.")
