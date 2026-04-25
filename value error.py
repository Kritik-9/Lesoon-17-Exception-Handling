try:
    x = int(input("Enter a whole number:  "))
except ValueError as y:
    print("Exception ocurred which is ", y)