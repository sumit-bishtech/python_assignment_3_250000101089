# Assignment 3 - Question 38

items = [int(x) for x in input("Enter numbers: ").split()]
unique = list(dict.fromkeys(items))
print("Without duplicates:", unique)
