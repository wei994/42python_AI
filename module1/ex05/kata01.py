kata = {
    "Python": "Guido van Rossun",
    "Ruby": "Yukihiro Matsumoto",
    "PHP": "Rasmus Lerdorf"
}


def ft_displaydic(var):
    try:
        if not isinstance(var, dict):
            raise AssertionError("The input should be dict")
        for key, value in var.items():
            print(f"{key} was created by {value}")
    except AssertionError as e:
        print(f"AssertionError :{e}")


def main():
    ft_displaydic(kata)


if __name__ == "__main__":
    main()
