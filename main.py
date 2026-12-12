from models.games.dice import DiceGame
from models.games.money_wheel import MoneyWheel
from models.games.simple_slot import SimpleSlot
from models.player import Player
from models.strategies import *
from engine import Engine

player = Player("Test", 100, 1, strategy= SorosStrategy())
dice = DiceGame(player)
wheel = MoneyWheel(player, player_targets = [1])
simple_slot = SimpleSlot(player)

dice.toggle_random_targets(2)

engine = Engine(player, simple_slot, standard_sleep_timer= 0.0)
engine.run(round_report = True)