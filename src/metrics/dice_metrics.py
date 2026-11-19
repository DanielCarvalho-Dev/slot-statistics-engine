from metrics.game_metrics import GameMetrics
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.models.games.dice import DiceGame

class DiceMetrics(GameMetrics):
    def __init__(self, game: 'DiceGame') -> None:
        super().__init__(game)
        self.hit_payout_ratio = 0.0

        if len(self.game.player_targets) > 0:
            self.hit_payout_ratio = self.game.payout_ratio / len(self.game.player_targets)

    def _update_custom_metrics(self):
        if len(self.game.player_targets) > 0:
            self.hit_payout_ratio = self.game.payout_ratio / len(self.game.player_targets)