#calculator 
def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    if n2 == 0:
        return "Error: Division by zero is not allowed."
    return n1 / n2


# Store operations in a dictionary
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}


# Calculator loop
while True:
    num1 = float(input("Enter first number: "))

    print("\nAvailable operations:")
    for symbol in operations:
        print(symbol)

    operation_symbol = input("Pick an operation: ")

    if operation_symbol not in operations:
        print("Invalid operation!")
        continue

    num2 = float(input("Enter second number: "))

    calculation_function = operations[operation_symbol]

    answer = calculation_function(num1, num2)

    print(f"{num1} {operation_symbol} {num2} = {answer}")

    should_continue = input(
        "Do you want to calculate again? Type 'yes' or 'no': "
    ).lower()

    if should_continue != "yes":
        print("Calculator closed.")
        break