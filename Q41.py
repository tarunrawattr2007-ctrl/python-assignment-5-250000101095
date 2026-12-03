# Write a program to check whether a specified file exists using standard file-related functions.

import os

filename = input("Enter file path: ")
if os.path.exists(filename):
    print("File/path exists.")
else:
    print("File/path does not exist.")
