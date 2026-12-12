from typing import TYPE_CHECKING
from metrics.game_metrics import GameMetrics

if TYPE_CHECKING:
    from models.games.simple_slot import SimpleSlot


class SimpleSlotMetrics(GameMetrics):
    def __init__(self, game: 'SimpleSlot'):
        super().__init__(game)

    def _update_custom_metrics(self):
        pass