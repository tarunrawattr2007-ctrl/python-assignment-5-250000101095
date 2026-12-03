# Write a program to count the total number of lines in a text file.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print("Total lines:", len(file.readlines()))
