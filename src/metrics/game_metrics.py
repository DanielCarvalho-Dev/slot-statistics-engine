from abc import ABC, abstractmethod

class GameMetrics(ABC):

    def __init__(self, game):
        self.game = game
        self.total_rounds: int = 0
        self.total_sub_rounds: int = 0
        self.player_wins: int = 0
        self.player_losses: int = 0
        self.player_hits: int = 0
        self.ties: int = 0
        self.player_last_bet: float = 0.0
        self.player_last_payout: float = 0.0
        self.player_total_wagered: float = 0
        self.player_total_payout: float = 0

    def update_metrics(self, player_bet: float, player_payout: float, sub_rounds: int = 1):
        self._update_base_metrics(player_bet, player_payout, sub_rounds)
        self._update_custom_metrics()

    def _update_base_metrics(self, player_bet: float, player_payout: float, sub_rounds: int = 1):
        self.total_rounds += 1
        self.total_sub_rounds += sub_rounds
        self.player_last_bet = player_bet
        self.player_last_payout = player_payout
        self.player_total_wagered += player_bet
        self.player_total_payout += player_payout

        if player_payout:
            self.player_hits += 1

        if player_bet < player_payout:
            self.player_wins += 1
        elif player_bet == player_payout:
            self.ties += 1
        else:
            self.player_losses += 1

    @property
    def player_win_rate(self) -> float:
        if self.total_rounds == 0:
            return 0.0
        return (self.player_wins / self.total_rounds) * 100

    @property
    def player_loss_rate(self) -> float:
        if self.total_rounds == 0:
            return 0.0
        return (self.player_losses / self.total_rounds) * 100

    @property
    def tie_rate(self) -> float:
        if self.total_rounds == 0:
            return 0.0
        return (self.ties / self.total_rounds) * 100

    @property
    def player_hit_rate(self) -> float:
        if self.total_rounds == 0:
            return 0.0
        return (self.player_hits / self.total_rounds) * 100

    @property
    def game_profit(self) -> float:
        return self.player_total_wagered - self.player_total_payout

    @property
    def current_rtp(self) -> float:
        if self.player_total_wagered == 0:
            return 0.0
        return (self.player_total_payout / self.player_total_wagered) * 100

    @abstractmethod
    def _update_custom_metrics(self):
        pass