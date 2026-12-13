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


def run_game():
    print("末世逃生")
    print("病毒爆发第7天，城市已经断电断水。")
    print("感染者在街上游荡，你必须逃到城郊安全区。")
    print("初始状态：体力 5，水 2，食物 2")
    time.sleep(1)

    state = init_state()
    current = "start"

    while True:
        scene = scenes[current]
        print(f"\n【{scene['title']}】")
        print(scene["desc"])

        if scene.get("is_end"):
            break