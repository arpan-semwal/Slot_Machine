import random
from constant import MAX_LINES, MIN_BET, MAX_BET

class SlotMachine:
    def __init__(self, rows=3, cols=3, symbol_count=None, symbol_value=None):
        self.rows = rows
        self.cols = cols
        self.symbol_count = symbol_count or {"A": 2, "B": 4, "C": 6, "D": 8}
        self.symbol_value = symbol_value or {"A": 5, "B": 4, "C": 3, "D": 2}

    # Spin the machine
    def spin(self):
        all_symbols = []
        for symbol, count in self.symbol_count.items():
            all_symbols.extend([symbol] * count)

        columns = []
        for _ in range(self.cols):
            current_symbols = all_symbols[:]
            column = []
            for _ in range(self.rows):
                value = random.choice(current_symbols)
                current_symbols.remove(value)
                column.append(value)
            columns.append(column)
        return columns

    # Display the spin
    def display(self, columns):
        for row in range(self.rows):
            line = " | ".join([column[row] for column in columns])
            print(line)

    # Check winnings
    def check_winnings(self, columns, lines, bet):
        winnings = 0
        winning_lines = []
        for line in range(lines):
            symbol = columns[0][line]
            for column in columns:
                if column[line] != symbol:
                    break
            else:
                winnings += self.symbol_value[symbol] * bet
                winning_lines.append(line + 1)
        return winning_lines, winnings

    # Play a round
    def play_round(self, player):
        print(f"\n{player.name}, your current balance is: ${player.balance}")

        # Get number of lines
        while True:
            lines = input(f"Enter number of lines to bet on (1-{MAX_LINES}): ")
            if lines.isdigit():
                lines = int(lines)
                if 1 <= lines <= MAX_LINES:
                    break
            print("Invalid number of lines.")

        # Get bet per line
        while True:
            bet = input(f"Enter bet per line (${MIN_BET}-{MAX_BET}): ")
            if bet.isdigit():
                bet = int(bet)
                if MIN_BET <= bet <= MAX_BET:
                    break
            print("Invalid bet amount.")

        total_bet = bet * lines
        if not player.place_bet(total_bet):
            print("Not enough balance!")
            return True  # Continue game anyway

        print(f"You are betting ${bet} on {lines} lines. Total bet: ${total_bet}")

        # Spin and display
        slots = self.spin()
        self.display(slots)

        # Check winnings
        winning_lines, winnings = self.check_winnings(slots, lines, bet)
        player.add_winnings(winnings)

        print(f"You won ${winnings} on lines {winning_lines if winning_lines else 'None'}")
        return True  # Keep playing
