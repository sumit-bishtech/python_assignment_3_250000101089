# Assignment 3 - Question 02

text = input("Enter a string: ").lower()
count = sum(1 for ch in text if ch in "aeiou")
print("Vowels:", count)
