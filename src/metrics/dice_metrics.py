from metrics.game_metrics import GameMetrics
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.models.games.dice import DiceGame

class DiceMetrics(GameMetrics):
    def __init__(self, game: 'DiceGame') -> None:
        super().__init__()
        self.game = game
        self.dice_sides: int = self.game.dice_sides
        self.player_targets: list = self.game.player_targets
        self.rtp: float = self.game.rtp
        self.base_payout_ratio = self.game.payout_ratio
        self.random_targets: bool = self.game.random_targets
        self.max_random_targets: int = self.game.max_random_targets
        self.last_roll: int = self.game.roll

        if len(self.game.player_targets) > 0:
            self.calculated_hit_payout_ratio = self.game.payout_ratio / len(self.game.player_targets)
        else:
            self.calculated_hit_payout_ratio = 0.0

    def _update_custom_metrics(self):
        self.dice_sides: int = self.game.dice_sides
        self.player_targets: list = self.game.player_targets
        self.rtp: float = self.game.rtp
        self.base_payout_ratio = self.game.payout_ratio
        if len(self.game.player_targets) > 0:
            self.calculated_hit_payout_ratio = self.game.payout_ratio / len(self.game.player_targets)
        else:
            self.calculated_hit_payout_ratio = 0.0
        self.random_targets: bool = self.game.random_targets
        self.max_random_targets: int = self.game.max_random_targets
        self.last_roll: int = self.game.roll