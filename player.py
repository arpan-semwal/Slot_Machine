class Player:
    def __init__(self, name, balance=0):  
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def place_bet(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def add_winnings(self, amount):
        self.balance += amount
