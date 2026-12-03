# Write a program to read a file and display only those lines that start with a particular character.

filename = input("Enter file name: ")
character = input("Enter starting character: ")
with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith(character):
            print(line, end="")
