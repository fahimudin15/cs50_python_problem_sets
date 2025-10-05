import sys
import random
from pyfiglet import Figlet

def main():
    figlet = Figlet()

    # Handle command-line arguments
    if len(sys.argv) == 1:
        # No arguments: use a random font
        font = random.choice(figlet.getFonts())
    elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"]:
        font = sys.argv[2]
        if font not in figlet.getFonts():
            sys.exit("Invalid usage")
    else:
        sys.exit("Invalid usage")

    # Set the font
    figlet.setFont(font=font)

    # Prompt user for input
    text = input("Input: ")

    # Output rendered text
    print(figlet.renderText(text))

main()
