from models.games.dice import DiceGame
from models.player import Player
from models.strategies import *
from engine import Engine

player = Player("Test", 100, 1, strategy= SorosStrategy())
dice = DiceGame(player)

dice.toggle_random_targets(2)

engine = Engine(player, dice, standard_sleep_timer= 0.0)
engine.run(round_report = True)