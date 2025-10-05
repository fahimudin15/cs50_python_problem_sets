import sys
import csv
from tabulate import tabulate

def main():
    # Check for exactly one command-line argument
    if len(sys.argv) != 2:
        sys.exit("Too few command-line arguments" if len(sys.argv) < 2 else "Too many command-line arguments")

    filename = sys.argv[1]

    # Check for .csv extension
    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    # Try to open and read the CSV file
    try:
        with open(filename) as file:
            reader = csv.reader(file)
            table = list(reader)
    except FileNotFoundError:
        sys.exit("File does not exist")

    # Print ASCII table using tabulate
    print(tabulate(table[1:], headers=table[0], tablefmt="grid"))

if __name__ == "__main__":
    main()
