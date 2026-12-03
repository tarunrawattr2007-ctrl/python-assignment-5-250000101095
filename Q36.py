# Write a program to find the longest word in a text file.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    words = file.read().split()
if words:
    print("Longest word:", max(words, key=len))
else:
    print("The file is empty.")
