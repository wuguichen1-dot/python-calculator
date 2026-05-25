def calculate(first_number, operator, second_number):
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number == 0:
            return "Error: cannot divide by zero"
        return first_number / second_number

    return "Error: unknown operator"


def main():
    print("Simple Python Calculator")
    print("Use +, -, *, or /")
    print("Type q at any time to quit")

    while True:
        first_text = input("First number: ")
        if first_text.lower() == "q":
            break

        operator = input("Operator: ")
        if operator.lower() == "q":
            break

        second_text = input("Second number: ")
        if second_text.lower() == "q":
            break

        try:
            first_number = float(first_text)
            second_number = float(second_text)
        except ValueError:
            print("Please enter valid numbers.")
            continue

        result = calculate(first_number, operator, second_number)
        print("Result:", result)
        print()

    print("Goodbye!")


if __name__ == "__main__":
    main()
