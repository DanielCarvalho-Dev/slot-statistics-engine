from models.games.base_game import BaseGame
from src.models.player import Player


class Engine:
    def __init__(self, player: Player, game: BaseGame, rounds_amount: int = 0):
        self.player = player
        self.game = game
        self.rounds_amount = rounds_amount

    def can_continue(self, current_round: int = 1) -> bool:
        has_funds = self.player.balance >= self.player.current_bet
        limits_ok = self.player.stop_limit < self.player.balance < self.player.profit_limit
        round_ok = (self.rounds_amount == 0) or (current_round <= self.rounds_amount)
        return limits_ok and round_ok and has_funds

    def play_round(self, current_round):
        self.player.bet()
        won, payout = self.game.play(self.player.current_bet)

        self.player.receive_payout(payout)
        self.player.update_streak_metrics(won, current_round)
        self.player.update_balance_metrics()

        self.player.current_bet = self.player.strategy.calculate(
            self.player.base_bet,
            self.player.current_bet,
            payout
        )

    def run(self, current_round: int = 1):
        while self.can_continue(current_round):
            self.play_round(current_round)
            current_round += 1