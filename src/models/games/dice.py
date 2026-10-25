import random
from models.games.game import Game
from metrics.dice_metrics import DiceMetrics
from views.console_views.dice_console_view import DiceConsoleView

class DiceGame(Game):
        def __init__(
                self,
                player,
                min_bet: float = 1,
                max_bet: float = 100,
                payout_ratio: float = 5.8,
                player_targets: list = None,
                dice_sides: int = 6
        ):
            super().__init__(player = player,game_name= "Dice", min_bet= min_bet, max_bet= max_bet)
            self.console = DiceConsoleView(self)
            self.payout_ratio = payout_ratio
            self.dice_sides = dice_sides
            self.random_targets = False
            self.max_random_targets = 1
            self.roll: int = None
            self.rtp: float = self.payout_ratio / self.dice_sides * 100

            if player_targets is None:
                self.player_targets = []
            else:
                self.player_targets = player_targets

            self.metrics = DiceMetrics(self)

        def play(self, current_bet: float) -> tuple[bool, float]:
            self.generate_outcome()

            if self.random_targets or not self.player_targets:
                self.player_targets.clear()
                self.random_targets = True
                self.player_targets.extend(random.sample(range(1, self.dice_sides + 1), self.max_random_targets))

            payout = self.get_player_payout(current_bet)
            self.metrics.update_metrics(current_bet, payout)
            return payout > 0, payout

        def generate_outcome(self) -> None:
            self.roll = random.randint(1, self.dice_sides)

        def get_outcome(self):
            return self.roll

        def get_player_payout(self, current_bet: float) -> float:
            if self.roll in self.player_targets:
                player_payout = current_bet / len(self.player_targets) * self.payout_ratio
                return player_payout
            return 0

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