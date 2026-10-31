from random import randint
from models.games.game import Game
from metrics.money_wheel_metrics import MoneyWheelMetrics
from views.console_views.money_wheel_console_view import MoneyWheelConsoleView

class MoneyWheel(Game):
    def __init__(
            self,
            player,
            min_bet: float = 1,
            max_bet: float = 100,
            wheel_slots = 52,
            player_targets: list = None,
    ):
        super().__init__(player = player,game_name= "Money Wheel", min_bet= min_bet, max_bet= max_bet)
        self.console = MoneyWheelConsoleView(self)
        self.slot = 1
        self.result = 1
        self.wheel_slots = wheel_slots
        self.wheel_factors = [1, 2, 5, 10]
        self.payout: float = 0

        if player_targets is None:
            self.player_targets = [1]
        else:
            self.player_targets = player_targets

        self.metrics = MoneyWheelMetrics(self)

    def play(self, current_bet: float):
        self.generate_outcome()

        self.payout = self.get_player_payout(current_bet)
        self.metrics.update_metrics(current_bet, self.payout)
        return self.payout > 0, self.payout

    def generate_outcome(self):
        self.slot = randint(1, self.wheel_slots)
        if self.slot <= 25:
            self.result = 1
        elif self.slot <= 42:
            self.result = 2
        elif self.slot <= 51:
            self.result = 5
        elif self.slot == 52:
            self.result = 10

    def get_outcome(self):
        return self.slot

    def get_player_payout(self, current_bet: float) -> float:
        player_payout = 0
        if self.result in self.player_targets:
            player_payout = self.result * current_bet + current_bet

        player_payout = player_payout / len(self.player_targets)
        return player_payout