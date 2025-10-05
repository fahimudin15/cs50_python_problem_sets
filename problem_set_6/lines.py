import sys
import os

def main():
    # Check for exactly one command-line argument
    if len(sys.argv) != 2:
        sys.exit("Too few command-line arguments" if len(sys.argv) < 2 else "Too many command-line arguments")

    filename = sys.argv[1]

    # Check for .py extension
    if not filename.endswith(".py"):
        sys.exit("Not a Python file")

    # Try to open the file
    try:
        with open(filename) as file:
            lines = file.readlines()
    except FileNotFoundError:
        sys.exit("File does not exist")

    # Count lines of code
    count = 0
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("#") or stripped == "":
            continue
        count += 1

    print(count)

if __name__ == "__main__":
    main()
