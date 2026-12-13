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


def check_condition(state, cond):
    """判断条件是否满足"""
    for k, v in cond.items():
        if k == "companion":
            if state[k] == v:
                return False
        elif isinstance(v, bool):
            if state[k] != v:
                return False
        else:
            if state[k] < v:
                return False
    return True


def apply_change(state, changes):
    """更新玩家状态"""
    for k, val in changes.items():
        if isinstance(val, bool):
            state[k] = val
        elif isinstance(val, str):
            state[k] = val
        else:
            state[k] += val