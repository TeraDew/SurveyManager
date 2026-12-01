import csv
import json
import logging
import os
import pathlib

from models import Point

logger = logging.getLogger(__name__)

class Storage:
    def __init__(self):
        self.path = pathlib.Path("./data/storage.json")
        os.makedirs(self.path.parent, exist_ok=True)

        self.points = {}
        if self.path.exists():
            self.points = self.load_points()

    def load_points(self):
        with open(self.path, "r", encoding="utf-8") as f:
            try:
                points: dict[str, dict] = json.load(f)
            except json.decoder.JSONDecodeError as e:
                logger.error("Invalid JSON in %s: %s", self.path, e)
                return {}

            if not isinstance(points,dict):
                logger.error("Expected JSON object in %s, got %s", self.path, type(points).__name__)
                return {}

            point_dict: dict[str, Point] = {}
            for k, v in points.items():
                if not isinstance(v,dict):
                    logger.warning("Skipping invalid entry '%s': expected object", key)
                    continue
                try:
                    point_dict[k] = Point(**v)
                except TypeError as e:
                    logger.warning("Skipping malformed point '%s': %s", k, e)
            return point_dict         

    def save(self, format="json"):
        if format.lower() == "csv":
            with open(
                self.path.with_suffix(".csv"), "w", newline="", encoding="utf-8"
            ) as f:
                fieldnames = []
                for v in self.points.values():
                    fieldnames = list(v.to_dict().keys())
                    break
                spamwriter = csv.DictWriter(f, fieldnames=fieldnames)
                spamwriter.writeheader()
                for v in self.points.values():
                    spamwriter.writerow(v.to_dict())

        elif format.lower() == "json":
            with open(self.path, "w", encoding="utf-8") as f:
                serializable_points = {k: v.to_dict() for k, v in self.points.items()}
                json.dump(serializable_points, f, ensure_ascii=False, indent=4)
