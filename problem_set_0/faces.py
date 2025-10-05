
def convert(text):
    """
    Convert :) to 🙂 and :( to 🙁 in the given text.
    """
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "🙁")
    return text


def main():
    """
    Prompt the user for input, convert faces, and print the result.
    """
    user_input = input("Enter your text: ")
    print(convert(user_input))

if __name__ == "__main__":
    main()
