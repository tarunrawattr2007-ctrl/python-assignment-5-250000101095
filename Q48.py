# Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os

path = input("Enter file or directory path: ")
print("Path exists:", os.path.exists(path))
if os.path.exists(path):
    print("Size in bytes:", os.path.getsize(path))
else:
    print("Size is unavailable because the path does not exist.")
