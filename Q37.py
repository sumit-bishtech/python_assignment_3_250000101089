# Assignment 3 - Question 37

numbers = [int(x) for x in input("Enter numbers: ").split()]
unique = sorted(set(numbers), reverse=True)
if len(unique) >= 2:
    print("Second largest:", unique[1])
else:
    print("At least two distinct values are required.")
