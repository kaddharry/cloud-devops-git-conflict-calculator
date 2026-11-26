def calculate(first_number, second_number, operator):  # merge conflict resolved
    """Perform a basic arithmetic operation on two numbers."""
    if operator == "+":
        return first_number + second_number
    elif operator == "-":
        return first_number - second_number
    elif operator == "*":
        return first_number * second_number
    elif operator == "/":
        if second_number == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first_number / second_number
    else:
        raise ValueError("Unsupported operator. Choose +, -, *, or /.")


def main():
    print("Simple Calculator")
    print("Operations: +  -  *  /")

    while True:
        try:
            first_number = float(input("Enter the first number: "))
            operator = input("Enter an operation (+, -, *, /): ").strip()
            second_number = float(input("Enter the second number: "))

            result = calculate(first_number, second_number, operator)
            print(f"Result: {result:g}")
        except ValueError as error:
            print(f"Input error: {error}")
        except ZeroDivisionError as error:
            print(f"Calculation error: {error}")

        again = input("Do another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
