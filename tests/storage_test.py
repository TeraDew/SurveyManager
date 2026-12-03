import pathlib
import random
import tempfile
import unittest

from manager import create_point
from models import Point
from storage import CSVStorage, JsonStorage


class TestStorageFunctions(unittest.TestCase):
    def setUp(self) -> None:
        random.seed(42)

        self.point_dict: dict[str, Point] = {}

        for i in range(1, 100):
            p1 = {
                "name": f"GPS_test{i:03d}",
                "x": random.uniform(382000, 383000),
                "y": random.uniform(2500000, 2501000),
                "z": random.uniform(20, 40),
                "description": "一级控制点",
            }
            create_point(p1, self.point_dict)
        p2 = {
            "name": "GPS_test200",
            "x": 383010.0,
            "y": 2501020.0,
            "z": 45.0,
            "description": "二级控制点",
        }
        create_point(p2, self.point_dict)
        self.target_name = "GPS_test200"

    def test_JSON_storage(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            file_path = pathlib.Path(tmp_dir) / "storage.json"
            writer = JsonStorage(path=file_path)
            writer.points = self.point_dict
            writer.save()

            self.assertTrue(file_path.exists())

            reader = JsonStorage(path=file_path)
            loaded = reader.load_points()
            points = loaded if isinstance(loaded, dict) else reader.points

            self.assertEqual(len(points), len(self.point_dict))
            self.assertIn(self.target_name, points)
            self.assertAlmostEqual(points[self.target_name].x, 383010.0, places=6)
            self.assertEqual(points[self.target_name].description, "二级控制点")

    def test_CSV_storage(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            file_path = pathlib.Path(tmp_dir) / "storage.csv"
            writer = CSVStorage(path=file_path)
            writer.points = self.point_dict
            writer.save()

            self.assertTrue(file_path.exists())

            reader = CSVStorage(path=file_path)
            loaded = reader.load_points()
            points = loaded if isinstance(loaded, dict) else reader.points

            self.assertEqual(len(points), len(self.point_dict))
            self.assertIn(self.target_name, points)
            self.assertAlmostEqual(points[self.target_name].x, 383010.0, places=6)
            self.assertEqual(points[self.target_name].description, "二级控制点")
