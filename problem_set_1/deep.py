# deep.py

def main():
    # Prompt the user for input
    answer = input("What is the Great Question of Life, the Universe and Everything? ")

            # Normalize the input (lowercase and strip spaces)
    answer = answer.strip().lower()

                    # Check valid answers
    if answer == "42" or answer == "forty-two" or answer == "forty two":
        print("Yes")
    else:
        print("No")

if __name__ == "__main__":
    main()
