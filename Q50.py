# Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

filename = "temporary_assignment_file.txt"
file = open(filename, "w", encoding="utf-8")
file.write("This is sample data stored in the file.")
file.close()

file = open(filename, "r", encoding="utf-8")
print("File contents:")
print(file.read())
file.close()

import os
os.remove(filename)
print("File closed and deleted successfully.")
