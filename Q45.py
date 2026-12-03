# Write a program to create a new directory using the os module.

import os

directory = input("Enter new directory name: ")
try:
    os.mkdir(directory)
    print("Directory created successfully.")
except FileExistsError:
    print("Directory already exists.")
