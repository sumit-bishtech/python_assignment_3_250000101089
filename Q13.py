# Assignment 3 - Question 13

text = input("Enter a string: ")
ch = input("Enter one character: ")
if ch:
    print("Starts with:", text.startswith(ch))
    print("Ends with:", text.endswith(ch))
else:
    print("No character entered.")
