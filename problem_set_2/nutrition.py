def main():
    fruit = input("Fruit: ").lower()
    calories = {
        "apple": 130,
        "avocado": 50,
        "banana": 110,
        "grapes": 90,
        "orange": 80,
        "peach": 60,
        "pear": 100,
        "pineapple": 50,
        "strawberries": 50,
        "sweet cherries": 100,
        "watermelon": 80
        
    }

    if fruit in calories:
        print(f"Calories: {calories[fruit]}")

main()
