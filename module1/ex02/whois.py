import sys

try:
    if len(sys.argv) > 2:
        raise AssertionError("more than one argument is provided")
    elif len(sys.argv) == 1:
        sys.exit()
    arg = sys.argv[1]
    if not arg.lstrip('-').isdigit():
        raise AssertionError("Error: the provided argument is not integer")
    num = int(arg)
    if num == 0:
        print("I'm Zero")
    elif num % 2 == 0:
        print("I'am Even")
    else:
        print("I'm Odd")
except AssertionError as e:
    print(f"AssertionError: {e}")
