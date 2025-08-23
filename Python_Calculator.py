import math

def calculator():
    while True:
        op = input("\nEnter operation (+, -, *, /, ^, √): ")

        # Initialize variables
        a = 0
        b = 0
        result = 0
        valid = True

        if op == "√":
            try:
                a = float(input("Enter number: "))
                if a >= 0:
                    result = math.sqrt(a)
                else:
                    print("Square root of a negative number is not allowed.")
                    valid = False
            except ValueError:
                print("Invalid input! Please enter a valid number.")
                valid = False
        else:
            try:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if op == "+":
                    result = a + b
                elif op == "-":
                    result = a - b
                elif op == "*":
                    result = a * b
                elif op == "/":
                    if b != 0:
                        result = a / b
                    else:
                        print("Cannot divide by zero.")
                        valid = False
                elif op == "^":
                    result = math.pow(a, b)
                else:
                    print("Invalid operation!")
                    valid = False
            except ValueError:
                print("Invalid input! Please enter valid numbers.")
                valid = False

        # Display result only if calculation was valid
        if valid:
            # যদি ফলাফল পূর্ণসংখ্যা হয় তাহলে integer আকারে দেখাবে
            if result == int(result):
                print(f"Result: {int(result)}")
            else:
                print(f"Result: {result}")

        # Continue or exit
        choice = input("Do you want to continue? (yes/no): ")
        if choice.lower() != "yes":
            print("Calculator closed.")
            break


# Run the calculator
calculator()


























