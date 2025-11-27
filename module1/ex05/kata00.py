import sys

kata = (19, 42, 21)


def ft_displaytuple(kata00):
    try:
        if not isinstance(kata00, tuple):
            raise AssertionError("Wrong type")
        print(f"The 3 numbers are: {kata00[0], kata00[1], kata00[2]}")
    except AssertionError as e:
        print(f"AssertionError: {e}")


def main():
    ft_displaytuple(kata)


if __name__ == "__main__":
    main()
