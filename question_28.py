num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, %): ")
num2 = float(input("Enter second number: "))
match operator:
    case '+':
        print(f"Result: {num1 + num2}")
    case '-':
        print(f"Result: {num1 - num2}")
    case '*':
        print(f"Result: {num1 * num2}")
    case '/':
        if num2 != 0:
            print(f"Result: {num1 / num2}")
        else:
            print("Cannot divide by zero!")
    case '%':
        if num2 != 0:
            print(f"Result: {num1 % num2}")
        else:
            print("Cannot take a remainder by zero!")
    case _:
        print("Invalid operator!")