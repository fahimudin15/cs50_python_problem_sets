# interpreter.py

def main():
    # Prompt the user for input
    expression = input("Expression: ")

    # Split the input into components
    x, operator, z = expression.split()

    # Convert x and z to integers
    x = int(x)
    z = int(z)

    # Perform the operation
    if operator == "+":
        result = x + z
    elif operator == "-":
        result = x - z
    elif operator == "*":
        result = x * z
    elif operator == "/":
        result = x / z
    else:
        print("Invalid operator")
        return

    # Output the result formatted to one decimal place
    print(f"{result:.1f}")

if __name__ == "__main__":
    main()
