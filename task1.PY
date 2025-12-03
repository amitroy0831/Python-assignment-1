def get_number(prompt):
    while True:
        try:
            s = input(prompt).strip()
            if s == "":
                print("Input cannot be empty. Please enter a number.")
                continue
            if '.' in s or 'e' in s or 'E' in s:
                return float(s)
            else:
                return int(s)
        except ValueError:
            print("Invalid number. Please try again.")

def main():
    a = get_number("Enter the first number: ")
    b = get_number("Enter the second number: ")

    print("\nAddition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)

    try:
        print("Division:", a / b)
    except ZeroDivisionError:
        print("Division: Error (division by zero)")

if _name_ == '_main_':
    main()
