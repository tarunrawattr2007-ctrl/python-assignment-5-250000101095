# Write a program to read all lines of a file using the readlines() function.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    for line in file.readlines():
        print(line, end="")
