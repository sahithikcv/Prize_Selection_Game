# the prize list --{ 10, 15, 150, 100,200, 1}
# players -- select method, score
# select method -- n=len(prize), score= list[0] , list[n-1], 
# classes -- game -- select method, 
# player -- score , how_selects
#  player1,   player2
# decision=player.how_select= left , right 
# select(prize_list,decision ):

#player1 score , result list-- 
#game -- prize list , method -- select 
# for player1.method()

# score of a player -- score -- method 9

class Game():
    def __init__(self, prize_list):
        self.prize_list = list(prize_list)
    
    def select(self, decision):
        if len(self.prize_list) == 0:
            return 0, self.prize_list
        
        n = len(self.prize_list)
        if decision == 'left':
            prize = self.prize_list[0]
            self.prize_list = self.prize_list[1:]
        else:
            prize = self.prize_list[n-1]
            self.prize_list = self.prize_list[:n-1]
        return prize, self.prize_list

class Player():
    def __init__(self, name):
        self.score = 0
        self.name = name
    
    def decision(self, prize_list):    
        return "left"
    
class Player2():
    def __init__(self, name):
        self.score = 0
        self.name = name
    
    def decision(self, prize_list):    
        return "right"

prize_list = [10, 15, 150, 100, 200, 1]
game = Game(prize_list)
player1 = Player("Player1")
player2 = Player2("Player2")

# Players alternate turns until all prizes are taken
while len(game.prize_list) > 0:
    # Player1 turn
    if len(game.prize_list) > 0:
        decision1 = player1.decision(game.prize_list)
        prize1, _ = game.select(decision1)
        player1.score += prize1
    
    # Player2 turn
    if len(game.prize_list) > 0:
        decision2 = player2.decision(game.prize_list)
        prize2, _ = game.select(decision2)
        player2.score += prize2

print("Player1 total score:", player1.score)
print("Player2 total score:", player2.score)

    
        
    

    
