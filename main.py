"""Console calculator."""
from calculator import add, subtract, multiply, divide

OPERATIONS = {
    '1': ('+', add),
    '2': ('-', subtract),
    '3': ('*', multiply),
    '4': ('/', divide),
}


def get_number(prompt: str) -> float:
    """Get a float number from user input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """Main program loop."""
    while True:
        print("\nChoose operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter operation number (1-5): ")

        if choice == '5':
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("Invalid choice. Please try again.")
            continue

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        symbol, func = OPERATIONS[choice]

        try:
            result = func(num1, num2)
            print(f"{num1} {symbol} {num2} = {result}")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()