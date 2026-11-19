from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.games.game import Game

class ConsoleView(ABC):
    def __init__(self, game: 'Game') -> None:
        self.game = game

    def final_report(self, total_rounds: int, average_payout) -> None:
        print(f'================================================================================\n'
              f'RELATÓRIO FINAL!\n'
              f'--------------------------------------------------------------------------------\n'
              f'Game: {self.game.game_name}\n'
              f'Player: {self.game.player.name}\n'
              f'Total rounds: {total_rounds}\n'
              f'Highest balance: {self.game.player.metrics.highest_balance:.2f}\n'
              f'Highest bet: {self.game.player.metrics.highest_bet}\n'
              f'Longest win streak: {self.game.player.metrics.longest_win_streak}\n'
              f'Longest win streak period: Rounds nº {self.game.player.metrics.longest_win_streak_pos[0]} to {self.game.player.metrics.longest_win_streak_pos[1]}\n'
              f'Longest lose streak: {self.game.player.metrics.longest_lose_streak}\n'
              f'Longest lose streak period: Rounds nº {self.game.player.metrics.longest_lose_streak_pos[0]} to {self.game.player.metrics.longest_lose_streak_pos[1]}\n'
              f'Games won: {self.game.player.metrics.games_won}\n'
              f'Games lose: {self.game.player.metrics.games_lose}\n'
              f'Average payout per round: {average_payout:.2f}\n'
              f'Practical RTP: {self.game.metrics.current_rtp:.2f}%\n'
              f'Total payout: {self.game.player.metrics.total_payout:.2f}\n'
              f'Total wagered: {self.game.player.metrics.total_wagered:.2f}\n'
              f'Total earned: {self.game.player.metrics.total_earned:.2f}\n'
              f'Final balance: {self.game.player.balance:.2f}\n'
              f'================================================================================')

    @abstractmethod
    def round_report(self, current_round, payout) -> None:
        pass