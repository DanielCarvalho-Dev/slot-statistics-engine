import random
from models.games.base_game import BaseGame

class DiceGame(BaseGame):
        def __init__(
                self,
                min_bet: float = 1,
                max_bet: float = 100,
                payout_ratio: float = 5.8,
                player_targets: list = None,
                dice_sides: int = 6
        ):
            super().__init__(game_name= "Dice", min_bet= min_bet, max_bet= max_bet)
            self.payout_ratio = payout_ratio
            self.dice_sides = dice_sides
            self.random_targets = False
            self.max_random_targets = 1

            if player_targets is None:
                self.player_targets = []
            else:
                self.player_targets = player_targets

        def play(self, current_bet: float) -> tuple[bool, float]:
            roll = random.randint(1, self.dice_sides)

            if self.random_targets or not self.player_targets:
                self.player_targets.clear()
                self.random_targets = True
                self.player_targets = random.sample(range(1, self.dice_sides + 1), self.max_random_targets)

            if roll in self.player_targets:
                player_payout = current_bet / len(self.player_targets) * self.payout_ratio
                return True, player_payout
            return False, 0

        def toggle_random_targets(self, max_random_targets: int = 1):
            if max_random_targets >= self.dice_sides:
                max_random_targets = self.dice_sides - 1

            if max_random_targets < 1:
                max_random_targets = 1

            if self.random_targets:
                self.random_targets = False
            else:
                self.max_random_targets = max_random_targets
                self.random_targets = True