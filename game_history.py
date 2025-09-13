class GameHistory:
    def __init__(self):
        self.total_spins = 0
        self.total_bet = 0
        self.total_won = 0
        self.rounds = []
        
        
    def add_round(self , bet , lines , winnings , balance):
        self.total_spins +=1
        self.total_bet += bet * lines
        self.total_won += winnings
        
        self.rounds.append({
            "spin":self.total_spins,
            "bet":bet,
            "lines":lines,
            "winnings":winnings,
            "balance_after":balance
        })
        
        
    def get_summary(self):
        return{
            "spins":self.total_spins,
            "total_bet":self.total_bet,
            "total_won":self.total_won,
            "net_result":self.total_won - self.total_bet
        }
        
        