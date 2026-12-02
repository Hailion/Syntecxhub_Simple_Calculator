import math

num1 = input('Enter a number: ')
# +, -, * and /, and also accepts ×, x and ÷
operator = input("Enter an operator (+, -, *, /): ")
num2 = input("Enter another number: ")
result = 0

num1 = float(num1)
num2 = float(num2)

if  isinstance(num1, (int, float)) and isinstance(num2, (int, float)):
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*' or operator == 'x' or operator == 'X':
        result = num1 * num2
    elif operator == '/' or operator == '÷':
        if num2 == 0:
            result = "Error: Division by zero is not allowed."
        else :
            result = num1 /num2
    else:
        print("Invalid operator. Please use +, -, *, /, ×, x, or ÷.")
    result = round(result, 2) if isinstance(result, (int, float)) else result
    print(f"The result of {num1} {operator} {num2} is: {result}")
else:
    print("Invalid input. Please enter valid numbers.") 

