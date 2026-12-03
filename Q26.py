# Write a program to demonstrate opening a file in append and read mode (a+).

with open("a_plus_demo.txt", "a+", encoding="utf-8") as file:
    file.write("Added using a+ mode.\n")
    file.seek(0)
    print(file.read())
