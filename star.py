def star_pyramid(n, invert=False):
    if not invert:
        # normal
        for row in range(1, n + 1):
            print(" " * (n - row) + "*" * (2 * row - 1))
    else:
        # inverted
        for row in range(n, 0, -1):
            print(" " * (n - row) + "*" * (2 * row - 1))


def alphabet_pyramid(n, invert=False):
    base_letter = 65  # ASCII 'A'

    if not invert:
        # normal
        for row in range(1, n + 1):
            print(" " * (n - row), end=" ")
            letter = base_letter
            for _ in range(row):
                print(chr(letter), end=" ")
                letter += 1
            print()
    else:
        # inverted
        for row in range(n, 0, -1):
            print(" " * (n - row), end=" ")
            letter = base_letter
            for _ in range(row):
                print(chr(letter), end=" ")
                letter += 1
            print()


def number_pyramid(n, invert=False):
    if not invert:
        # normal
        for row in range(1, n + 1):
            print(" " * (n - row), end="")
            for num in range(1, 2 * row):
                print(num, end="")
            print()
    else:
        # inverted
        for row in range(n, 0, -1):
            print(" " * (n - row), end="")
            for num in range(1, 2 * row):
                print(num, end="")
            print()


# ============================
# MAIN MENU
# ============================

def run():
    print("Choose a pattern:")
    print("1. Stars")
    print("2. Alphabet")
    print("3. Numbers")

    pattern = input("Enter 1, 2, or 3: ")

    invert_choice = input("Invert? (y/n): ")

    invert = invert_choice.lower() == "y"

    n = int(input("How many rows?: "))

    if pattern == "1":
        star_pyramid(n, invert)
    elif pattern == "2":
        alphabet_pyramid(n, invert)
    elif pattern == "3":
        number_pyramid(n, invert)
    else:
        print("Invalid choice.")


run()
