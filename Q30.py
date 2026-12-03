# Write a program to demonstrate the use of close() and check whether a file is closed.

filename = input("Enter file name: ")
file = open(filename, "r", encoding="utf-8")
print(file.read())
file.close()
print("Is file closed?", file.closed)
