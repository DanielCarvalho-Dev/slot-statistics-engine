import random
from models.games.base_game import BaseGame

class DiceGame(BaseGame):
        def __init__(
                self,
                min_bet: float,
                max_bet: float, 
                payout_ratio: float = 5.8,
                player_targets: list = None,
                dice_sides: int = 6
        ):
            super().__init__(game_name= "Dice", min_bet= min_bet, max_bet= max_bet)
            self.player_targets = player_targets if player_targets is not None else [1]
            self.payout_ratio = payout_ratio
            self.dice_sides = dice_sides

        def play(self, current_bet: float) -> tuple[bool, float]:
            roll = random.randint(1, self.dice_sides)


            if roll in self.player_targets:
                player_payout = current_bet / len(self.player_targets) * self.payout_ratio
                return True, player_payout
            return False, 0