from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.player import Player


class PlayerMetrics:
    def __init__(self, player: "Player") -> None:
        self.player = player
        self.games_won = 0
        self.games_lose = 0
        self.win_streak = 0
        self.lose_streak = 0
        self.longest_win_streak = 0
        self.longest_lose_streak = 0
        self.longest_win_streak_pos = [0, 0]
        self.longest_lose_streak_pos = [0, 0]
        self.highest_balance = player.balance
        self.lowest_balance = player.balance
        self.highest_bet = player.base_bet
        self.lowest_bet = player.base_bet
        self.highest_payout = 0
        self.lowest_payout = float("inf")
        self.total_payout = 0
        self.total_wagered = 0
        self.total_earned = 0

    def update_metrics(self, won: bool, current_round: int, payout: float, bet_amount: float) -> None:
        self._update_streak_metrics(won, current_round)
        self._update_balance_metrics(payout, bet_amount)

    def _update_streak_metrics(self, won: bool, current_round: int) -> None:
        if won:
            self.games_won += 1
            self.lose_streak = 0
            self.win_streak += 1

            if self.win_streak > self.longest_win_streak:
                self.longest_win_streak = self.win_streak

                self.longest_win_streak_pos[0] = current_round - self.longest_win_streak + 1
                self.longest_win_streak_pos[1] = current_round

        else:
            self.games_lose += 1
            self.win_streak = 0
            self.lose_streak += 1

            if self.lose_streak > self.longest_lose_streak:
                self.longest_lose_streak = self.lose_streak

                self.longest_lose_streak_pos[0] = current_round - self.longest_lose_streak + 1
                self.longest_lose_streak_pos[1] = current_round

    def _update_balance_metrics(self, payout: float, bet_amount: float) -> None:
        self.total_payout += payout
        self.total_wagered += self.player.current_bet
        self.total_earned = self.total_payout - self.total_wagered

        if self.player.balance > self.highest_balance:
            self.highest_balance = self.player.balance

        if self.player.balance < self.lowest_balance:
            self.lowest_balance = self.player.balance

        if bet_amount > self.highest_bet:
            self.highest_bet = bet_amount

        if bet_amount < self.lowest_bet:
            self.lowest_bet = bet_amount

        if payout > self.highest_payout:
            self.highest_payout = payout

        if 0 < payout < self.lowest_payout:
            self.lowest_payout = payout

    @property
    def safe_lowest_payout(self) -> float:
        return self.lowest_payout if self.lowest_payout != float("inf") else 0.0