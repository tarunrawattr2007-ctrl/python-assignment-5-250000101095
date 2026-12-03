# Write a program to display only those lines of a file that contain a particular word.

filename = input("Enter file name: ")
word = input("Enter word to search: ")
with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        if word in line:
            print(line, end="")
