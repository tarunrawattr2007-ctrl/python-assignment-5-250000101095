# Write a program to demonstrate opening a file in write and read mode (w+).

with open("w_plus_demo.txt", "w+", encoding="utf-8") as file:
    file.write("Written using w+ mode.")
    file.seek(0)
    print(file.read())
