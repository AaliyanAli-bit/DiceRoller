import random


def roll_dice(amount=1):
    results = []
    for _ in range(amount):
        results.append(random.randint(1, 6))
    return results


def get_dice_art(value):
    faces = {
        1: ("+-------+", "|       |", "|   *   |", "|       |", "+-------+"),
        2: ("+-------+", "| *     |", "|       |", "|     * |", "+-------+"),
        3: ("+-------+", "| *     |", "|   *   |", "|     * |", "+-------+"),
        4: ("+-------+", "| *   * |", "|       |", "| *   * |", "+-------+"),
        5: ("+-------+", "| *   * |", "|   *   |", "| *   * |", "+-------+"),
        6: ("+-------+", "| *   * |", "| *   * |", "| *   * |", "+-------+"),
    }
    return faces.get(value)


def display_dice(rolls):
    for row in range(5):
        print("   ".join(get_dice_art(val)[row] for val in rolls))


def main():
    print("====================================")
    print("       DICE ROLLING SIMULATOR       ")
    print("====================================\n")

    total_rolls = 0
    history = []

    while True:
        choice = input("Roll dice? (y/n): ").strip().lower()

        if choice == "n":
            print("\nExiting simulator.")
            break
        elif choice == "y":
            count_input = input("How many dice would you like to roll? (1-5): ").strip()
            if count_input.isdigit():
                count = int(count_input)
                if 1 <= count <= 5:
                    rolls = roll_dice(count)
                    total_rolls += count
                    history.extend(rolls)

                    print("\nResults:")
                    display_dice(rolls)
                    print(f"Values: {rolls}")
                    print(f"Total Sum: {sum(rolls)}\n")
                else:
                    print("Please enter a number between 1 and 5.\n")
            else:
                print("Invalid input. Please enter a valid number.\n")
        else:
            print("Invalid option. Please enter 'y' to roll or 'n' to stop.\n")

    print("\n====================================")
    print("           SESSION SUMMARY          ")
    print("====================================")
    print(f"Total Dice Rolled: {total_rolls}")
    if total_rolls > 0:
        print(f"Overall Average Value: {sum(history) / total_rolls:.2f}")
    print("====================================")


if __name__ == "__main__":
    main()