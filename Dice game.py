import random

class Game:
    def __init__(self, player_name):
        self.player_name = player_name
        self.chance = []
        self.score = 0

    def rolling(self):
        n = int(input(f"Enter number of rolls for {self.player_name}: "))
        self.chance = []

        for i in range(n):
            num = random.randint(1, 6)
            self.chance.append(num)

        self.score = sum(self.chance)

    def show_result(self):
        print(f"{self.player_name} rolled: {self.chance}")
        print(f"{self.player_name} score: {self.score}")


class Result:
    def winner(self, player1, player2):
        if player1.score > player2.score:
            print(f"{player1.player_name} won with score {player1.score}")
        elif player2.score > player1.score:
            print(f"{player2.player_name} won with score {player2.score}")
        else:
            print("Match Tie")

a = Game("A")
b = Game("B")

a.rolling()
a.show_result()

b.rolling()
b.show_result()

r = Result()
r.winner(a, b)
