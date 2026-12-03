# Assignment 3 - Question 43

items = [10, 20, 30, 40]
value = int(input("Enter element to find: "))
if value in items:
    print("Index:", items.index(value))
else:
    print("Element not found.")
