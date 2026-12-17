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

        print(scene["prompt"])
        sel = input("请输入A/B/C：").upper()
        while sel not in scene["choices"]:
            sel = input("输入A/B/C：").upper()

        opt = scene["choices"][sel]
        if "cond" in opt:
            ok = check_condition(state, opt["cond"])
            if ok:
                print(opt["msg_ok"])
                apply_change(state, opt["set_ok"])
            else:
                print(opt["msg_no"])
                if "set_no" in opt:
                    apply_change(state, opt["set_no"])
                if state.get("dead"):
                    print("游戏结束")
                    return
        else:
            print(opt["msg"])
            apply_change(state, opt["set"])

        if state["hp"] <= 0:
            print("你体力耗尽，游戏结束。")
            return

        current = scene["next"]

    # 结局判定
    print("\n==== 结局 ====")
    if state["wounded"]:
        print("感染结局：你的伤口开始发作，没能进入安全区。")
    elif state["companion"] != "" and state["hp"] >= 4:
        print("完美结局：你和小瑜一起平安到达安全区，活了下来。")
    elif state["companion"] != "":
        print("扶持结局：你受了重伤，但和小瑜一起活了下来。")
    elif state["hp"] >= 3:
        print("独行结局：你一个人成功逃到了安全区。")
    else:
        print("重伤结局：你勉强到达安全区，但身体已经受了重伤。")
    print("游戏结束")