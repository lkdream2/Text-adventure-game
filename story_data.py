# story_data.py
scenes = {
    "start": {
        "title": "公寓",
        "desc": "你醒来时，整栋楼很安静，门外传来奇怪的声音。你必须马上决定先拿什么。",
        "prompt": "A. 撬开邻居家门找工具  B. 拿手电和水  C. 直接离开",
        "choices": {
            "A": {
                "msg": "你找到了一根撬棍。",
                "set": {"crowbar": True}
            },
            "B": {
                "msg": "你拿到手电和一瓶水。",
                "set": {"light": True, "water": 3}
            },
            "C": {
                "msg": "你什么也没拿，立刻离开了公寓。",
                "set": {}
            }
        },
        "next": "stairs"
    },"next": "stairs"
    },
    "stairs": {
        "title": "楼梯间",
        "desc": "楼梯口有感染者堵着，它们听见声音后慢慢转了过来。",
        "prompt": "A. 硬冲过去  B. 从排水管爬下去  C. 躲在房间里等它们离开",
        "choices": {
            "A": {
                "cond": {"crowbar": True},
                "msg_ok": "你用撬棍开路，顺利冲下楼梯。",
                "msg_no": "你空手硬冲，被感染者抓伤，体力-2。",
                "set_ok": {},
                "set_no": {"wounded": True, "hp": -2}
            },
            "B": {
                "msg": "排水管很滑，你摔了下去，体力-1。",
                "set": {"hp": -1}
            },
            "C": {
                "cond": {"water": 1},
                "msg_ok": "你躲在房间里等待，消耗了一些水。",
                "msg_no": "你没有水，干等着消耗了体力，体力-1。",
                "set_ok": {"water": -1},
                "set_no": {"hp": -1}
            }
        }}