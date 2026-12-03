# Write a program to read a file and write its contents into another file in reverse character order.

source = input("Enter source file: ")
destination = input("Enter destination file: ")
with open(source, "r", encoding="utf-8") as file:
    contents = file.read()
with open(destination, "w", encoding="utf-8") as file:
    file.write(contents[::-1])
print("Reversed content saved to", destination)
