# Write a program to count the total number of characters in a text file.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print("Total characters:", len(file.read()))
