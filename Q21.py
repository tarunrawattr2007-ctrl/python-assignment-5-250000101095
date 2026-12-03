# Write a program to demonstrate opening a file in read mode (r).

filename = input("Enter file name: ")
file = open(filename, "r", encoding="utf-8")
print(file.read())
file.close()
