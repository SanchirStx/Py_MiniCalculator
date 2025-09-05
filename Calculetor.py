def Calculator():
    while True:
        print("\nCalculator: [+] Add, [-] Subtract, [*] Multiply, [/] Divide, [%] Modulus, [q] Quit")
        operation = input("Choose an operation: ")
        if operation == 'q':
            print("Exiting Calculator.")
            break
        if operation not in ['+', '-', '*', '/', '%']:
            print("Invalid operation. Please try again.")
            continue
        if operation in ['+', '-', '*', '/', '%']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numeric values.")
                continue
            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                    continue
                result = num1 / num2
            elif operation == '%':
                result = num1 % num2
            print(f"The result is: {result}")

Calculator()