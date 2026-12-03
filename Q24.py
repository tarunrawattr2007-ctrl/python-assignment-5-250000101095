# Write a program to demonstrate opening a file in read and write mode (r+).

filename = input("Enter file name: ")
with open(filename, "r+", encoding="utf-8") as file:
    print("Existing content:", file.read())
    file.write("\nText added using r+ mode.")
