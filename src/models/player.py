from models.strategies import *


class Player:
    def __init__(
            self,
            name: str,
            balance: float,
            base_bet: float,
            stop_limit = None,
            profit_limit = None,
            strategy: BettingStrategy = None,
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

    def bet(self):
        self.balance -= self.current_bet
        if self.current_bet > self.highest_bet:
            self.highest_bet = self.current_bet

    def streak(self, won: bool, current_round: int = 0):
        if won:
            self.win_streak += 1
            self.lose_streak = 0
        else:
            self.lose_streak += 1
            self.win_streak = 0

        if self.highest_win_streak < self.win_streak:
            self.highest_win_streak = self.win_streak
            self.highest_win_streak_pos[0] = current_round - self.highest_win_streak + 1
            self.highest_win_streak_pos[1] = current_round

        if self.highest_lose_streak < self.lose_streak:
            self.highest_lose_streak = self.lose_streak
            self.highest_lose_streak_pos[0] = current_round - self.highest_lose_streak + 1
            self.highest_lose_streak_pos[1] = current_round