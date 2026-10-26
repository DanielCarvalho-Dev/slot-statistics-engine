from models.strategies import *
from metrics.player_metrics import PlayerMetrics


class Player:
    def __init__(
            self,
            name: str,
            balance: float,
            base_bet: float,
            stop_limit = 0,
            profit_limit = float('inf'),
            strategy: BettingStrategy = FixedStrategy()
    ):
        self.name = name
        self.balance = balance
        self.base_bet = base_bet
        self.current_bet = base_bet
        self.stop_limit = stop_limit
        self.profit_limit = profit_limit
        self.strategy = strategy or FixedStrategy()

        self.metrics = PlayerMetrics(self)

    def bet(self):
        self.balance -= self.current_bet

    def receive_payout(self, payout: float):
        self.balance += payout