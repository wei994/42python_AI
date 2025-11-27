kata = (0, 4, 132.42222, 10000, 12345.67)


def displaykata4(var):
    print(f"module_{var[0]:02d}, ex_{var[1]:02d} : {var[2]:.2f}, \
{var[3]:.2e}, {var[4]:.2e}")


def main():
    displaykata4(kata)


if __name__ == "__main__":
    main()
