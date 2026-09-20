class Player:
    def __init__(
            self,
            name: str,
            balance: float,
            base_bet: float,
            stop_loss = None,
            take_profit = None,
            strategy = None
    ):
        self.name = name
        self.balance = balance
        self.base_bet = base_bet
        self.current_bet = base_bet
        self.stop_loss = stop_loss
        self.take_profit = take_profit
        self.strategy = strategy

    def update_bet(self, last_win: bool) -> None:
        if self.strategy:
            self.strategy.update_bet(last_win)
        else:
            self.base_bet = min(self.balance, self.base_bet)