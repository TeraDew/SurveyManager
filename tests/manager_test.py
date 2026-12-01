import random
import unittest

from manager import (
    Rect,
    create_point,
    delete_point,
    read_point,
    search_point_by_height,
    search_point_by_rectangle,
    update_point,
)
from models import Point


class TestPointFunctions(unittest.TestCase):
    def setUp(self) -> None:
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
            "description": "一级控制点",
        }
        create_point(p2, self.point_dict)

    def test_create_and_read(self) -> None:
        created = create_point(
            {
                "name": "GPS_test100",
                "x": 382034.0,
                "y": 2500020.0,
                "z": 25.0,
                "description": "一级控制点",
            },
            self.point_dict,
        )
        self.assertEqual(created.name, "GPS_test100")
        self.assertIsNotNone(read_point("GPS_test100", self.point_dict))
        self.assertIsNone(read_point("NOT_EXIST", self.point_dict))

    def test_create_duplicate_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            create_point(
                {
                    "name": "GPS_test001",
                    "x": 382034.0,
                    "y": 2500020.0,
                    "z": 25.0,
                    "description": "一级控制点",
                },
                self.point_dict,
            )

    def test_create_invalid_point_dict_type(self) -> None:
        with self.assertRaises(TypeError):
            create_point(
                {
                    "name": "GPS_test001",
                    "x": 382034.0,
                    "y": 2500020.0,
                    "z": 25.0,
                },
                self.point_dict,
            )

    def test_update_existing_point(self) -> None:
        updated = Point(
            name="GPS_test001",
            x=382036.0,
            y=2500025.0,
            z=23.0,
            description="二级控制点",
        )
        update_point(updated, self.point_dict)
        result = read_point("GPS_test001", self.point_dict)
        self.assertEqual(result.x, 382036.0)
        self.assertEqual(result.y, 2500025.0)
        self.assertEqual(result.z, 23.0)
        self.assertEqual(result.description, "二级控制点")

    def test_update_missing_point_raises_key_error(self) -> None:
        updated = Point(
            name="NO_SUCH",
            x=382036.0,
            y=2500025.0,
            z=23.0,
            description="三级控制点",
        )
        with self.assertRaises(KeyError):
            update_point(updated, self.point_dict)

    def test_delete_point(self) -> None:
        delete_point("GPS_test001", self.point_dict)
        self.assertTrue("GPS_test001" not in self.point_dict)
        with self.assertRaises(KeyError):
            delete_point("GPS_test001", self.point_dict)

    def test_search_by_rectangle(self) -> None:
        rect = Rect(383001, 2501001, 383101, 2501101)
        result = search_point_by_rectangle(rect, self.point_dict)
        self.assertEqual([p.name for p in result], ["GPS_test200"])

    def test_search_by_height_and_reversed_bounds(self) -> None:
        height_range = (41, 46)
        result = search_point_by_height(*height_range, self.point_dict)
        self.assertEqual([p.name for p in result], ["GPS_test200"])

        reversed_height = (46, 41)
        result = search_point_by_height(*reversed_height, self.point_dict)
        self.assertEqual([p.name for p in result], ["GPS_test200"])

        self.assertEqual(search_point_by_height(10.0, 19.0, {}), [])


if __name__ == "__main__":
    unittest.main()
