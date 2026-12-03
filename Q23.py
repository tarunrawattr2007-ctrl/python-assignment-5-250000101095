# Write a program to demonstrate opening a file in append mode (a).

filename = input("Enter file name: ")
text = input("Enter text to append: ")
with open(filename, "a", encoding="utf-8") as file:
    file.write(text + "\n")
print("Data appended.")
