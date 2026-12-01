# Calculator

# Addition
def add(x: float, y: float) -> float:
    return x + y

# Subtraction
def subtract(x: float, y: float) -> float:
    return x - y

# Multiplication
def multiply(x: float, y: float) -> float:
    return x * y

# Division
def divide(x: float, y: float) -> float:
    return x / y

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def main():
    # Get valid expression from user
    while True:
        expression = input("Expression: ").strip().split()
        if len(expression) == 3 and expression[1] in operations:
            try:
                x, y = float(expression[0]), float(expression[2])
                break
            except ValueError:
                print("Invalid Expression")
                continue

    z = expression[1]
    try:
        result = operations[z](x, y)
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return

    print(f"{result:.2f}")
    
    
            

if __name__ == "__main__":
    main()