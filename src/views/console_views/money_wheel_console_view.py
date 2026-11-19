from views.console_views.game_console_view import ConsoleView
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from models.games.money_wheel import MoneyWheel

class MoneyWheelConsoleView(ConsoleView):
    def __init__(self, game: 'MoneyWheel'):
        super().__init__(game)

    def round_report(self, current_round, payout) -> None:
        print(f'Round {current_round}º: '
              f'Player {self.game.player.name} = {self.game.player_targets} |'
              f' Wheel slot {self.game.slot} = {self.game.result} |'
              f' Bet = {self.game.player.current_bet:.2f} |'
              f' Payout ratio = {self.game.metrics.hit_payout_ratio} |'
              f' Payout = {payout:.2f} |'
              f' Balance = {self.game.player.balance:.2f} |'
              f' Current RTP = {self.game.metrics.current_rtp:.2f}% |')