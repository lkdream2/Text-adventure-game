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
        }
        "next": "shop"
    },
    "shop": {
        "title": "便利店",
        "desc": "便利店里货架基本空了，但仓库里可能还有物资。",
        "prompt": "A. 撬开仓库门  B. 捡货架上剩下的东西  C. 直接去药店",
        "choices": {
            "A": {
                "cond": {"crowbar": True},
                "msg_ok": "你撬开仓库，拿到了很多食物和水。",
                "msg_no": "你没有工具，弄出声音引来了感染者，体力-2。",
                "set_ok": {"food": 3, "water": 2},
                "set_no": {"hp": -2}
            },
            "B": {
                "msg": "你在货架下找到了一点食物和水。",
                "set": {"food": 1, "water": 1}
            },
            "C": {
                "msg": "绕路走很累，体力-1。",
                "set": {"hp": -1}
            }
        },
        "next": "drugstore"
    },
    "drugstore": {
        "title": "药店",
        "desc": "药店里有抗生素，货架下面还传来一个女孩的求救声。",
        "prompt": "A. 救她  B. 只拿药  C. 直接离开",
        "choices": {
            "A": {
                "msg": "你救出了女孩，她叫小瑜。你拿到了抗生素，她决定跟你一起走。",
                "set": {"hp": -1, "med": 1, "companion": "小瑜"}
            },
            "B": {
                "msg": "你只拿走了抗生素，没有救她。",
                "set": {"med": 1}
            },
            "C": {
                "msg": "你没有理会求救，离开了药店。",
                "set": {}
            }
        },
        "next": "subway"
    },
    "subway": {
        "title": "地铁隧道",
        "desc": "隧道很黑，但是去安全区的近路。",
        "prompt": "A. 开手电快速通过  B. 摸黑靠墙走  C. 走地面绕行",
        "choices": {
            "A": {
                "cond": {"light": True},
                "msg_ok": "手电照亮前方，你很快穿过了隧道。",
                "msg_no": "你没有手电，摔倒受伤，体力-2。",
                "set_ok": {},
                "set_no": {"hp": -2}
            },
            "B": {
                "msg": "摸黑走路很艰难，体力-1。",
                "set": {"hp": -1}
            },
            "C": {
                "msg": "地面感染者很多，你一路逃跑，体力-2。",
                "set": {"hp": -2}
            }
        },
        "next": "bridge"
    },
    "bridge": {
        