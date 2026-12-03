# Write a program to merge the contents of two text files into a third file.

file1 = input("Enter first file: ")
file2 = input("Enter second file: ")
destination = input("Enter output file: ")
with open(file1, "r", encoding="utf-8") as f1:
    first = f1.read()
with open(file2, "r", encoding="utf-8") as f2:
    second = f2.read()
with open(destination, "w", encoding="utf-8") as out:
    out.write(first)
    out.write("\n")
    out.write(second)
print("Files merged into", destination)
