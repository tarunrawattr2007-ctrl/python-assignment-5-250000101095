# Write a program to change the file pointer position using seek().

filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    file.seek(5)
    print("Pointer position after seek:", file.tell())
    print("Content from that position:", file.read())
