from views.console_views.game_console_view import ConsoleView
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.games.dice import DiceGame

class DiceConsoleView(ConsoleView):
    def __init__(self, game: 'DiceGame'):
        super().__init__(game)

    def round_report(self, current_round, payout) -> None:
        print(f'Round {current_round}º: '
              f'Player {self.game.player.name} = {self.game.player_targets} |'
              f' Dice = {self.game.roll} | Bet = {self.game.player.current_bet:.2f} |'
              f' Payout ratio = {self.game.metrics.hit_payout_ratio} |'
              f' Payout = {payout:.2f} |'
              f' Saldo = {self.game.player.balance:.2f}')