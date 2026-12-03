"""Harsh Tyagi — timeline display and visited-scene tracking."""

class TimelineManager:
    def __init__(self):
        self.visited_scenes = []

    def get_events(self, case):
        return list(case["timeline"])

    def get_explanation(self, case):
        return list(case["explanation"])

    def mark_scene_visited(self, scene_index):
        if scene_index not in self.visited_scenes:
            self.visited_scenes.append(scene_index)

    def has_visited(self, scene_index):
        return scene_index in self.visited_scenes

    def reset(self):
        self.visited_scenes.clear()
