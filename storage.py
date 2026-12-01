import json
import os
import pathlib

from models import Point


class Storage:
    def __init__(self):
        self.path = pathlib.Path("./data/storage.json")
        os.makedirs(self.path.parent, exist_ok=True)
        if self.path.exists():
            self.points = self.load_points()

    def load_points(self):
        with open(self.path, "r", encoding="utf-8") as f:
            try:
                points: dict[str, dict] = json.load(f)
                return {k: Point(**v) for k, v in points.items()}
            except json.decoder.JSONDecodeError as e:
                return {}

    def save(self, format="json"):
        if format.lower() == "csv":
            with open(
                self.path.with_suffix(self.path.suffix + ".csv"), "w", encoding="utf-8"
            ) as f:
                for v in self.points.values():
                    f.writelines(",".join(v.to_dict().keys()) + "\n")
                    break
                for v in self.points.values():
                    f.writelines(
                        ",".join([str(x) for x in v.to_dict().values()]) + "\n"
                    )
        elif format.lower() == "json":
            with open(self.path, "w", encoding="utf-8") as f:
                serializable_points = {k: v.to_dict() for k, v in self.points.items()}
                json.dump(serializable_points, f, ensure_ascii=False, indent=4)
