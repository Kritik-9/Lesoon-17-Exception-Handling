try:
    n1, n2 = eval(input("Please enter two numbers separated with a comma that you want to divide."))
    res = n1//n2
    print(res)
except ZeroDivisionError:
    print("Division by 0 is a crime.")
except SyntaxError:
    print("Numbers should be separated with a comma like this: x, y .")
except:
    print("Invalid input.")
else:
    print("No exceptions.")
finally:
    print("Goodbye!")