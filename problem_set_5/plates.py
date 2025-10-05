def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    # Rule 1: Length must be between 2 and 6 characters
    if not (2 <= len(s) <= 6):
        return False

    # Rule 2: Must start with at least two letters
    if not (s[0].isalpha() and s[1].isalpha()):
        return False

    # Rule 3: Numbers must come at the end and not start with 0
    number_started = False
    for char in s:
        if char.isdigit():
            if not number_started:
                number_started = True
                if char == '0':
                    return False
        elif number_started:
            return False  # Letter after number is invalid

    # Rule 4: No periods, spaces, or punctuation
    if not s.isalnum():
        return False

    return True

if __name__ == "__main__":
    main()
