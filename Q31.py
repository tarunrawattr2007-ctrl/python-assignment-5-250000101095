# Write a program to count the number of vowels in a text file.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read().lower()
print("Number of vowels:", sum(ch in "aeiou" for ch in contents))
