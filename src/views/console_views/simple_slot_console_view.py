from views.console_views.game_console_view import ConsoleView
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from models.games.simple_slot import SimpleSlot

class SimpleSlotConsoleView(ConsoleView):
    def __init__(self, game: 'SimpleSlot'):
        super().__init__(game)

    def round_report(self, current_round, payout) -> None:
        print(f'Round {current_round}º: '
              f'Player {self.game.player.name}| '
              f'Bet = {self.game.player.current_bet:.2f} | '
              f'Payout = {payout:.2f} | '
              f'Payer lines {self.game.payer_lines} | '
              f'Payer simbols {self.game.payer_symbols} | '
              f'Balance = {self.game.player.balance:.2f} | '
              f'Current RTP = {self.game.metrics.current_rtp:.2f}% |')