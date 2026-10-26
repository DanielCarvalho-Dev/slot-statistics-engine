from models.games.game import Game
from models.player import Player
from time import sleep


class Engine:
    def __init__(self, player: Player, game: Game, rounds_amount: int = 0, standard_sleep_timer: float = 0.3):
        self.player = player
        self.game = game
        self.rounds_amount = rounds_amount
        self.standard_sleep_timer = standard_sleep_timer

    def can_continue(self, current_round: int = 1) -> bool:
        has_funds = self.player.balance >= self.player.current_bet
        limits_ok = self.player.stop_limit < self.player.balance < self.player.profit_limit
        round_ok = (self.rounds_amount == 0) or (current_round <= self.rounds_amount)
        return limits_ok and round_ok and has_funds

    def play_round(self, current_round: int, round_report: bool = False) -> None:
        played_bet = self.player.current_bet

        self.player.bet()
        won, payout = self.game.play(played_bet)

        self.player.receive_payout(payout)

        self.player.metrics.update_metrics(won, current_round, payout, played_bet)

        if round_report:
            self.game.console.round_report(current_round, payout, self.game)
            sleep(self.standard_sleep_timer)

        self.player.current_bet = self.player.strategy.calculate(
            self.player.base_bet,
            played_bet,
            payout
        )

    def run(self, start_round: int = 1, round_report: bool = False, final_report: bool = True):
        current_round = start_round
        while self.can_continue(current_round):
            self.play_round(current_round, round_report)
            current_round += 1

        total_rounds = current_round - start_round
        average_payout = float((self.player.metrics.total_payout / total_rounds) if total_rounds > 0 else 0.0)

        if final_report:
            self.game.console.final_report(total_rounds, average_payout)