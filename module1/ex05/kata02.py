kata = (2019, 9, 25, 3, 30)


def ft_displaydate(var):
    print(f"{var[1]:02d}/{var[2]:02d}/{var[0]:04d} {var[3]:02d}:{var[4]:02d}")


def main():
    ft_displaydate(kata)


if __name__ == "__main__":
    main()
