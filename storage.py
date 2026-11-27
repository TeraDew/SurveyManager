import json
import os
import pathlib

from models import Point


class Storage:
    def __init__(self):
        self.path = pathlib.Path("./data/storage.json")
        os.makedirs(self.path.parent, exist_ok=True)
        if self.path.exists():
            self.load_points()

    def load_points(self):
        with open(self.path, "r", encoding="utf-8") as f:
            try:
                points: dict[str, Point] = json.load(f)
                return points
            except json.decoder.JSONDecodeError as e:
                return {}

    def save_points(self, points: dict[str, Point]):
        with open(self.path, "w", encoding="utf-8") as f:
            serializable_points = {k: v.to_dict() for k, v in points.items()}
            json.dump(serializable_points, f, ensure_ascii=False, indent=4)
