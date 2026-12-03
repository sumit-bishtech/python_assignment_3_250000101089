# Assignment 3 - Question 07

text = input("Enter a string: ")
digits = sum(1 for ch in text if ch.isdigit())
alphabets = sum(1 for ch in text if ch.isalpha())
special = sum(1 for ch in text if not ch.isalnum() and not ch.isspace())
print("Digits:", digits, "Alphabets:", alphabets, "Special characters:", special)
