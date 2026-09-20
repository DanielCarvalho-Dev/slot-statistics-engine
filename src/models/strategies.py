import random
from abc import abstractmethod, ABC

class BettingStrategy(ABC):
    @abstractmethod
    def calculate(self, base_bet: float, current_bet: float, last_payout: float) -> float:
        pass


class FixedStrategy(BettingStrategy):
    def calculate(self, base_bet: float, current_bet: float, last_payout: float) -> float:
        return base_bet


class RandomStrategy(BettingStrategy):
    def __init__(self, min_factor: float = 1, max_factor: float = 5):
        self.min_factor = min_factor
        self.max_factor = max_factor

    def calculate(self, base_bet: float, current_bet: float, last_payout: float) -> float:
        factor = round(random.uniform(self.min_factor, self.max_factor), 2)
        return base_bet * factor


class MartingaleStrategy(BettingStrategy):
    def __init__(self, multiplier: int = 2, max_runs: int = 4):
        self.multiplier = multiplier
        self.max_runs = max_runs
        self.current_run = 0

    def calculate(self, base_bet: float, current_bet: float, last_payout: float) -> float:
        if last_payout >= current_bet or (self.current_run >= self.max_runs):
            self.current_run = 0
            return base_bet
        self.current_run += 1
        return current_bet * self.multiplier


class SorosStrategy(BettingStrategy):
    def __init__(self, max_runs: int = 3):
        self.max_runs = max_runs
        self.current_run = 0

    def calculate(self, base_bet: float, current_bet: float, last_payout: float) -> float:
        if last_payout < (current_bet * 1.1) or (self.current_run >= self.max_runs):
            self.current_run = 0
            return base_bet
        self.current_run += 1
        return last_payout