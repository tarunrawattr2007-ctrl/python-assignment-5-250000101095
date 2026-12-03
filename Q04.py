# Write a program to read a file line by line using the readline() function.

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    while True:
        line = file.readline()
        if not line:
            break
        print(line, end="")
