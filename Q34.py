# Write a program to count the occurrences of a particular word in a text file.

filename = input("Enter file name: ")
word = input("Enter word: ")
with open(filename, "r", encoding="utf-8") as file:
    words = file.read().split()
print("Occurrences:", sum(w == word for w in words))
