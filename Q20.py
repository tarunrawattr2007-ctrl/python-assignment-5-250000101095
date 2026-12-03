# Write a program to store the first 100 natural numbers in a text file.

with open("natural_numbers.txt", "w", encoding="utf-8") as file:
    file.write(" ".join(str(n) for n in range(1, 101)))
print("First 100 natural numbers saved.")
