# Write a program to append additional text to an existing file.

filename = input("Enter existing file name: ")
extra = input("Enter text to append: ")
with open(filename, "a", encoding="utf-8") as file:
    file.write(extra + "\n")
print("Text appended successfully.")
