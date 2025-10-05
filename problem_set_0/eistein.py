
def main():

    mass = int(input("Enter mass in kilograms: "))

    # Speed of light (in meters per second)
    c = 300000000  # or 3 * 10^8

    # Apply Einstein's equation: E = mc^2
    energy = mass * (c ** 2)

    # Output the result as an integer
    print(energy)



if __name__ == "__main__":
    main()
