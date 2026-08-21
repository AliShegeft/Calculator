

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return a ** b


print("Welcome to my program.")




while True:

    operators = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
        "^": power,

    }




    try:
        num1 = float(input("Enter the number please: "))
    except ValueError:
        print("Please enter a number")
        continue

    operator = input("Please enter a operator: ")
    while operator not in operators:
        print("Please enter a valid operator")
        operator = input("Please enter a operator: ")

    try:
        num2 = float(input("Enter the number please: "))
    except ValueError:
        print("Please enter a number")






    if operator in operators:
        result = operators[operator](num1, num2)

        if result.is_integer():
            result = int(result)
            print(result)
        else:
            result = float(result)
            print(result)

    else:
        print("Please enter a valid operator")
        continue



    again = input("Would you like to continue? (Y/N): ").lower()
    while again not in ['y', 'n']:
        print("Please enter y or n.")
        again = input("Would you like to continue? (Y/N): ").lower()

    if again == 'y':
            continue

    elif again == 'n':
        print("Goodbye!")
        break













