# Write a program to rename a text file and then display its contents.

import os

old_name = input("Enter current file name: ")
new_name = input("Enter new file name: ")
if os.path.isfile(old_name):
    os.rename(old_name, new_name)
    with open(new_name, "r", encoding="utf-8") as file:
        print(file.read())
else:
    print("File does not exist.")
