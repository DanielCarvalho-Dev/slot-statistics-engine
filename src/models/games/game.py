from abc import ABC, abstractmethod

class Game(ABC):
    def __init__(
            self,
            player,
            game_name: str,
            min_bet: float = 1,
            max_bet: float = 2000):
        self.player = player
        self.game_name = game_name
        self.min_bet = min_bet
        self.max_bet = max_bet

    @abstractmethod
    def play(self, current_bet: float) -> tuple[bool, float]:
        pass

    @abstractmethod
    def generate_outcome(self):
        pass

    @abstractmethod
    def get_outcome(self):
        pass

    @abstractmethod
    def get_player_payout(self, current_bet: float):
        pass