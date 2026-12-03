# Write a program to delete an existing file using the os module.

import os

filename = input("Enter file name to delete: ")
if os.path.isfile(filename):
    os.remove(filename)
    print("File deleted successfully.")
else:
    print("File does not exist.")
