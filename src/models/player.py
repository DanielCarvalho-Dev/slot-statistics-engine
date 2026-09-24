from models.strategies import *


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
        self.win_streak = 0
        self.lose_streak = 0
        self.highest_win_streak = 0
        self.highest_lose_streak = 0
        self.highest_win_streak_pos = [0, 0]
        self.highest_lose_streak_pos = [0, 0]
        self.highest_balance = balance
        self.highest_bet = base_bet
        self.lowest_balance = balance
        self.lowest_bet = base_bet

    def bet(self):
        self.balance -= self.current_bet

    def receive_payout(self, payout: float):
        self.balance += payout
        if self.balance > self.highest_balance:
            self.highest_balance = self.balance

    def update_streak_metrics(self, won: bool, current_round: int = 0):
        if won:
            self.win_streak += 1
            self.lose_streak = 0

            if self.highest_win_streak < self.win_streak:
                self.highest_win_streak = self.win_streak
                self.highest_win_streak_pos[0] = current_round - self.highest_win_streak + 1
                self.highest_win_streak_pos[1] = current_round
        else:
            self.lose_streak += 1
            self.win_streak = 0

            if self.highest_lose_streak < self.lose_streak:
                self.highest_lose_streak = self.lose_streak
                self.highest_lose_streak_pos[0] = current_round - self.highest_lose_streak + 1
                self.highest_lose_streak_pos[1] = current_round

    def update_balance_metrics(self):
        if self.balance > self.highest_balance:
            self.highest_balance = self.balance
        if self.balance < self.lowest_balance:
            self.lowest_balance = self.balance