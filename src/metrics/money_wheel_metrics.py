from metrics.game_metrics import GameMetrics
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.models.games.money_wheel import MoneyWheel


class MoneyWheelMetrics(GameMetrics):
    def __init__(self, game: 'MoneyWheel'):
        super().__init__(game)
        self.hit_payout_ratio = 0.0

        if len(self.game.player_targets ) > 0:
            self.hit_payout_ratio = self.game.payout / len(self.game.player_targets)

    def _update_custom_metrics(self):
        if len(self.game.player_targets ) > 0:
            self.hit_payout_ratio = self.game.payout / len(self.game.player_targets) / self.game.player.current_bet