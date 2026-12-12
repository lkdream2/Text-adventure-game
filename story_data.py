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
    }}