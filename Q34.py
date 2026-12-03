# Assignment 3 - Question 34

items = [10, 20, 30, 40]
index = int(input("Enter index to remove: "))
if -len(items) <= index < len(items):
    removed = items.pop(index)
    print("Removed:", removed)
else:
    print("Invalid index.")
print(items)
