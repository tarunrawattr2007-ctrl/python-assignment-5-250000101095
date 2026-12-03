# Write a program to count the number of digits and special characters in a text file.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
digits = sum(ch.isdigit() for ch in contents)
special = sum(not ch.isalnum() and not ch.isspace() for ch in contents)
print("Digits:", digits)
print("Special characters:", special)
