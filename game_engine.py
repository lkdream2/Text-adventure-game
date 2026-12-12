# game_engine.py
import time
from story_data import scenes


def init_state():
    return {
        "hp": 5,
        "water": 2,
        "food": 2,
        "crowbar": False,
        "light": False,
        "med": 0,
        "companion": "",
        "wounded": False
    }