import string
import sys


def text_analyzer(texts=None):
    """This function counts the number of upper characters,
    lower characters, punctuation and spaces in a given text"""
    try:
        if texts is None:
            texts = input("what is the text to analyze")
        if not isinstance(texts, str):
            raise AssertionError("argument is not a string")

        total_printable = sum(1 for c in texts if c.isprintable())
        upper_count = sum(1 for c in texts if c.isupper())
        lower_count = sum(1 for c in texts if c.islower())
        punctuation_count = sum(1 for c in texts if c in string.punctuation)
        space_count = sum(1 for c in texts if c.isspace())

        print(f"The text contains {total_printable} printable character(s)")
        print(f"{upper_count} upper letter(s)")
        print(f"{lower_count} lower letter")
        print(f"{punctuation_count} punctuation mark(s)")
        print(f"{space_count} space(s)")
    except AssertionError as e:
        print(f"AssertionError:{e}")

def main():
    try:
        if len(sys.argv) > 2:
            raise AssertionError("more than one argument is provided")
        arg = sys.argv[1] if len(sys.argv) > 1 else None
        text_analyzer(arg)
    except AssertionError as e:
        print(f"AssertionError: {e}")

if __name__ == "__main__":
    main()
