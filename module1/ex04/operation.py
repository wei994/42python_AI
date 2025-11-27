import sys


def ft_operations(num1, num2):
    print(f"Sum: {num1 + num2}")
    print(f"Difference: {num1 - num2}")
    print(f"Product: {num1 * num2}")
    if num2 == 0:
        print("Quotient: ERROR (division by zero)")
        print("Remainder: ERROR (module by zero)")
    else:
        print(f"Quotient: {num1 / num2}")
        print(f"Remainder: {num1 % num2}")


def main():
    if len(sys.argv) == 1:
        print(f"Usage: python operations.py <number1> <number2>\
            \nExample:\npython operations.py 10 3")
        sys.exit()
    try:
        if len(sys.argv) > 3:
            raise AssertionError("too many arguments")
        elif len(sys.argv) < 3:
            raise AssertionError("too few arguments")
        else:
            arg1 = sys.argv[1]
            arg2 = sys.argv[2]
            try:
                num1 = int(arg1)
                num2 = int(arg2)
            except ValueError:
                print(f"AssertionError: only integers")
                sys.exit()
            ft_operations(num1, num2)
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
