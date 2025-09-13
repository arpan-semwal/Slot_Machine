import tkinter as tk
from tkinter import ttk, messagebox
from player import Player
from slot_machine import SlotMachine
from constant import SYMBOL_COUNT, SYMBOL_VALUE, ROWS, COLS, MAX_LINES, MIN_BET, MAX_BET

class GameHistory:
    def __init__(self):
        self.total_spins = 0
        self.total_bet = 0
        self.total_won = 0
        self.rounds = []

    def add_round(self, bet, lines, winnings, balance):
        self.total_spins += 1
        self.total_bet += bet * lines
        self.total_won += winnings
        self.rounds.append({
            "spin": self.total_spins,
            "bet": bet,
            "lines": lines,
            "winnings": winnings,
            "balance_after": balance
        })

    def get_summary(self):
        return {
            "spins": self.total_spins,
            "total_bet": self.total_bet,
            "total_won": self.total_won,
            "net_result": self.total_won - self.total_bet
        }

class SlotGameGui:
    def __init__(self, root):
        self.root = root
        self.root.title("Slot Machine Game")
        self.root.config(bg="#1e1e1e")
        self.slot_machine = SlotMachine()
        self.player = None
        self.history = GameHistory()
        self.start_screen()

    def start_screen(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#1e1e1e")
        frame.pack(pady=50)

        tk.Label(frame, text="Enter your name:", fg="white", bg="#1e1e1e", font=("Arial", 12)).pack(pady=5)
        self.name_entry = tk.Entry(frame, font=("Arial", 12))
        self.name_entry.pack(pady=5)

        tk.Label(frame, text="Enter deposit amount:", fg="white", bg="#1e1e1e", font=("Arial", 12)).pack(pady=5)
        self.deposit_entry = tk.Entry(frame, font=("Arial", 12))
        self.deposit_entry.pack(pady=5)

        tk.Button(frame, text="Start Game", bg="#4caf50", fg="white", font=("Arial", 12, "bold"), width=20,
                  command=self.start_game).pack(pady=20)

    def start_game(self):
        name = self.name_entry.get().strip()
        deposit = self.deposit_entry.get().strip()

        if not name:
            messagebox.showerror("Error", "Name cannot be empty!")
            return
        if not deposit.isdigit():
            messagebox.showerror("Error", "Deposit must be a number!")
            return
        if int(deposit) <= 0:
            messagebox.showerror("Error", "Deposit must be greater than zero!")
            return

        self.player = Player(name, int(deposit))
        self.game_screen()

    def game_screen(self):
        self.clear_window()

        # Player info frame
        info_frame = tk.Frame(self.root, bg="#1e1e1e")
        info_frame.pack(pady=10)
        tk.Label(info_frame, text=f"Welcome {self.player.name}!", fg="white", bg="#1e1e1e",
                 font=("Arial", 16, "bold")).pack()
        self.balance_label = tk.Label(info_frame, text=f"Balance: ${self.player.balance}", fg="yellow",
                                      bg="#1e1e1e", font=("Arial", 14))
        self.balance_label.pack()

        # Betting frame
        bet_frame = tk.Frame(self.root, bg="#1e1e1e")
        bet_frame.pack(pady=10)
        tk.Label(bet_frame, text="Number of lines (1-3):", fg="white", bg="#1e1e1e", font=("Arial", 12)).grid(row=0,
                                                                                                             column=0,
                                                                                                             padx=5,
                                                                                                             pady=5)
        self.lines_entry = tk.Entry(bet_frame, font=("Arial", 12), width=5)
        self.lines_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(bet_frame, text="Bet per line:", fg="white", bg="#1e1e1e", font=("Arial", 12)).grid(row=1, column=0,
                                                                                                     padx=5, pady=5)
        self.bet_entry = tk.Entry(bet_frame, font=("Arial", 12), width=5)
        self.bet_entry.grid(row=1, column=1, padx=5, pady=5)

        # Buttons frame
        button_frame = tk.Frame(self.root, bg="#1e1e1e")
        button_frame.pack(pady=10)
        tk.Button(button_frame, text="Spin", bg="#f44336", fg="white", font=("Arial", 12, "bold"), width=12,
                  command=self.spin).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="View History", bg="#2196f3", fg="white", font=("Arial", 12, "bold"), width=12,
                  command=self.show_history).grid(row=0, column=1, padx=10)
        tk.Button(button_frame, text="Quit", bg="#9e9e9e", fg="white", font=("Arial", 12, "bold"), width=12,
                  command=self.root.quit).grid(row=0, column=2, padx=10)

        # Result display
        self.result_label = tk.Label(self.root, text="", fg="white", bg="#333333", font=("Arial", 14), width=40,
                                     height=8, relief="sunken", bd=2)
        self.result_label.pack(pady=20)

    def spin(self):
        bet = self.bet_entry.get().strip()
        lines = self.lines_entry.get().strip()

        # Validations
        if not bet:
            messagebox.showerror("Error", "Bet cannot be empty!")
            return
        if not lines:
            messagebox.showerror("Error", "Lines cannot be empty!")
            return
        if not bet.isdigit() or not lines.isdigit():
            messagebox.showerror("Error", "Bet and lines must be numbers!")
            return

        bet = int(bet)
        lines = int(lines)

        if lines < 1 or lines > 3:
            messagebox.showerror("Error", "Lines must be between 1 and 3!")
            return
        if bet < MIN_BET or bet > MAX_BET:
            messagebox.showerror("Error", f"Bet per line must be between {MIN_BET} and {MAX_BET}!")
            return

        total_bet = bet * lines
        if not self.player.place_bet(total_bet):
            messagebox.showerror("Error", "Not enough balance for this bet!")
            return

        # Spin
        try:
            columns = self.slot_machine.spin()
            winning_lines, winnings = self.slot_machine.check_winnings(columns, lines, bet)
        except Exception as e:
            messagebox.showerror("Error", f"Spin failed: {str(e)}")
            return

        self.player.add_winnings(winnings)
        self.history.add_round(bet, lines, winnings, self.player.balance)

        result_text = "\n".join([" | ".join(col) for col in zip(*columns)])
        result_text += f"\n\nYou bet ${total_bet}, won ${winnings}!"
        self.result_label.config(text=result_text, bg="#4caf50" if winnings > 0 else "#f44336")
        self.balance_label.config(text=f"Balance: ${self.player.balance}")

    def show_history(self):
        if not self.history.rounds:
            messagebox.showinfo("History", "No spins yet.")
            return

        history_window = tk.Toplevel(self.root)
        history_window.title("Game History")
        history_window.geometry("600x400")
        history_window.config(bg="#1e1e1e")

        # Table
        cols = ("Spin", "Bet", "Lines", "Winnings", "Balance")
        tree = ttk.Treeview(history_window, columns=cols, show="headings")
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, anchor="center", width=100)
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        for r in self.history.rounds:
            tree.insert("", "end", values=(r["spin"], r["bet"], r["lines"], r["winnings"], r["balance_after"]))

        summary = self.history.get_summary()
        summary_label = tk.Label(history_window,
                                 text=f"Spins: {summary['spins']}, Total Bet: ${summary['total_bet']}, Total Won: ${summary['total_won']}, Net Result: ${summary['net_result']}",
                                 fg="yellow", bg="#1e1e1e", font=("Arial", 12, "bold"))
        summary_label.pack(pady=10)

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    gui = SlotGameGui(root)
    root.mainloop()
