from random import randint
from models.games.game import Game
from metrics.simple_slot_metrics import SimpleSlotMetrics
from views.console_views.simple_slot_console_view import SimpleSlotConsoleView


class SimpleSlot(Game):
    def __init__(
        self,
        player,
        min_bet: float = 1,
        max_bet: float = 100,
    ):
        super().__init__(player=player, game_name="Simple Slot", min_bet=min_bet, max_bet=max_bet)
        self.console = SimpleSlotConsoleView(self)
        self.payout: float = 0.0
        self.payer_lines: list[int] = []
        self.payer_symbols: list[str] = []
        self.grid = [[None for _ in range(3)] for _ in range(3)]

        self.symbols: dict[str, tuple[int, float]] = {
            "bronze": (60, 1.2),
            "silver": (43, 1.55),
            "gold": (28, 4.3),
            "diamond": (20, 5.25),
            "wild": (13, 14.0),
        }

        self.pay_lines = (
            # lines (1 to 3)
            ((0, 0), (0, 1), (0, 2)),
            ((1, 0), (1, 1), (1, 2)),
            ((2, 0), (2, 1), (2, 2)),

            # diagonals (4 and 5)
            ((0, 0), (1, 1), (2, 2)),
            ((0, 2), (1, 1), (2, 0)),
        )

        self.metrics = SimpleSlotMetrics(self)

    def play(self, current_bet: float) -> tuple[bool, float]:
        self.generate_outcome()
        self.payout = self.get_player_payout(current_bet)
        self.metrics.update_metrics(current_bet, self.payout)

        return self.payout > 0, self.payout

    def generate_outcome(self):
        max_range = max(chance for chance, _ in self.symbols.values())

        for row in range(len(self.grid)):
            for col in range(len(self.grid[row])):
                self.grid[row][col] = randint(1, max_range)

        self._generate_symbols()

    def get_outcome(self):
        return self.grid

    def get_player_payout(self, current_bet: float) -> float:
        player_payout = 0.0
        bet_per_line = current_bet / len(self.pay_lines)
        self.payer_lines = []
        self.payer_symbols = []

        for line_number, line in enumerate(self.pay_lines, start=1):
            non_wild = {self.grid[r][c] for r, c in line if self.grid[r][c] != "wild"}

            if not non_wild:
                player_payout += bet_per_line * self.symbols["wild"][1]
                self.payer_lines.append(line_number)
                self.payer_symbols.append("wild")
            elif len(non_wild) == 1:
                symbol = next(iter(non_wild))
                player_payout += bet_per_line * self.symbols[symbol][1]
                self.payer_lines.append(line_number)
                self.payer_symbols.append(symbol)

        if len(self.payer_lines) == len(self.pay_lines):
            player_payout *= 10.0

        return player_payout

    def _generate_symbols(self):
        thresholds = sorted(
            ((symbol_name, chance) for symbol_name, (chance, _) in self.symbols.items()),
            key=lambda item: item[1],
        )

        for row in range(len(self.grid)):
            for col in range(len(self.grid[row])):
                value = self.grid[row][col]

                for symbol_name, threshold in thresholds:
                    if value <= threshold:
                        self.grid[row][col] = symbol_name
                        break