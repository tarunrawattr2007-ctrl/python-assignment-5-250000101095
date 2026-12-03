# Write a program to demonstrate opening a file in write mode (w).

with open("write_mode_demo.txt", "w", encoding="utf-8") as file:
    file.write("This file was opened in write mode.")
print("Data written to file.")
