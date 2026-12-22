# test_game_engine.py
from story_data import scenes
def test_scene_keys():
    for sid, s in scenes.items():
        assert "title" in s
        assert "desc" in s
def test_next_exist():
    for s in scenes.values():
        if "next" in s:
            assert s["next"] in scenes