# Write a program to count the number of uppercase and lowercase letters in a file.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
upper = sum(ch.isupper() for ch in contents)
lower = sum(ch.islower() for ch in contents)
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
