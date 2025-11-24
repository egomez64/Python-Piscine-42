import sys


def sumarize(text: str):
    """Count each type of character in a text and return it in a dict."""
    punct = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    return {
        "nb_char": len(text),
        "nb_upper": sum(1 for i in text if i.isupper()),
        "nb_lower": sum(1 for i in text if i.islower()),
        "nb_space": sum(1 for i in text if i.isspace()),
        "nb_digit": sum(1 for i in text if i.isdigit()),
        "nb_punct": sum(1 for i in text if i in punct)
    }


def print_sum(sumarize: dict[str, int]):
    """Display the number of each type of character in a text."""
    print(f"The text contains {sumarize['nb_char']} characters :")
    print(f"{sumarize['nb_upper']} upper letters")
    print(f"{sumarize['nb_lower']} lower letters")
    print(f"{sumarize['nb_punct']} punctuation marks")
    print(f"{sumarize['nb_space']} spaces")
    print(f"{sumarize['nb_digit']} digits")


def main():
    sentence = str()
    if len(sys.argv) == 1:
        print("What is the text to count?")
        sentence = input()
    elif len(sys.argv) == 2:
        sentence = sys.argv[1]
    else:
        print("AssertionError: more than one argument is provided")
    print_sum(sumarize(sentence))


if __name__ == "__main__":
    main()
