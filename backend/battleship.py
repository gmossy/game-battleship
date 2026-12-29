import random

# Ship sizes: name -> length
SHIPS = {
    "Carrier": 5,
    "Battleship": 4,
    "Cruiser": 3,
    "Submarine": 3,
    "Destroyer": 2,
}

def create_board(size=10):
    return [["~"] * size for _ in range(size)]

def print_board(board, title=""):
    if title:
        print(f"\n--- {title} ---")
    print("   " + " ".join(f"{i:2}" for i in range(10)))
    for i, row in enumerate(board):
        print(f"{i:2} | " + " ".join(f"{cell:2}" for cell in row))

def place_ships_randomly(board):
    ships = {}
    for name, length in SHIPS.items():
        placed = False
        while not placed:
            horizontal = random.choice([True, False])
            if horizontal:
                row = random.randint(0, 9)
                col = random.randint(0, 10 - length)
                cells = [(row, col + i) for i in range(length)]
            else:
                row = random.randint(0, 10 - length)
                col = random.randint(0, 9)
                cells = [(row + i, col) for i in range(length)]

            if all(board[r][c] == "~" for r, c in cells):
                for r, c in cells:
                    board[r][c] = "S"
                ships[name] = set(cells)
                placed = True
    return ships

def get_guess(guessed):
    while True:
        raw = input("Enter guess (e.g. 3 5 or 3,5): ").strip().replace(",", " ")
        parts = raw.split()
        if len(parts) != 2:
            print("Enter two numbers: row column")
            continue
        try:
            row, col = int(parts[0]), int(parts[1])
        except ValueError:
            print("Enter numbers only.")
            continue
        if not (0 <= row <= 9 and 0 <= col <= 9):
            print("Out of bounds: use 0-9.")
            continue
        if (row, col) in guessed:
            print("You already guessed that!")
            continue
        return row, col

def main():
    print("Welcome to Battleship!")
    print("Sink all 5 ships. Enter guesses as: row column  (0-9)")

    true_board = create_board()
    ships = place_ships_randomly(true_board)
    player_board = create_board()  # What the player sees
    guessed = set()
    remaining = set(SHIPS.keys())
    hits = 0
    total_ship_cells = sum(SHIPS.values())

    while remaining:
        print_board(player_board, "Your Board  (~ = water, X = hit, O = miss)")
        print(f"Ships remaining: {', '.join(sorted(remaining))}  |  Hits: {hits}/{total_ship_cells}")

        row, col = get_guess(guessed)
        guessed.add((row, col))

        if true_board[row][col] == "S":
            player_board[row][col] = "X"
            hits += 1
            print(f"Hit at {row},{col}!")
            # Check sunk ships
            for name in list(remaining):
                if all(player_board[r][c] == "X" for r, c in ships[name]):
                    remaining.remove(name)
                    print(f"🎉 You sank the {name}!")
            if not remaining:
                break
        else:
            player_board[row][col] = "O"
            print(f"Miss at {row},{col}.")

    print_board(player_board, "Final Board")
    print_board(true_board, "Enemy Ships (S)")
    print(f"\nYou win! Game over in {len(guessed)} guesses.")

if __name__ == "__main__":
    main()
