# Assignment 3 - Question 40

a = [int(x) for x in input("Enter first list: ").split()]
b = [int(x) for x in input("Enter second list: ").split()]
print("Common elements:", list(dict.fromkeys(x for x in a if x in b)))
