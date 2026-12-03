# Write a program to search for a specific word in a file and display whether it exists.

filename = input("Enter file name: ")
word = input("Enter word to search: ")
with open(filename, "r", encoding="utf-8") as file:
    exists = word in file.read().split()
print("Word exists in file." if exists else "Word does not exist in file.")
