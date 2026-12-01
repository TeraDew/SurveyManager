import json
import random

import manager
from models import Point
from storage import Storage


def main():
    try:
        store = Storage()
    except json.decoder.JSONDecodeError as e:
        print("can not decode json. ", e)

    for i in range(10000):
        p1 = {
            "name": f"GPS_test{i:05d}",
            "x": random.uniform(382000, 383000),
            "y": random.uniform(2500000, 2501000),
            "z": random.uniform(20, 40),
            "description": "一级控制点",
        }
        try:
            manager.create_point(p1, store.points)
        except ValueError as e:
            print("create point error: ", e)

    store.save()

    print("points saved.")

    read_point = manager.read_point("GPS_test00003", store.points)
    print(read_point)
    try:
        manager.delete_point("GPS_test00004", store.points)
    except KeyError as e:
        print("error", e)

    update_p1 = {
        "name": "GPS_test00003",
        "x": 382501.123,
        "y": 2500501.456,
        "z": 35.68,
        "description": "测试修改一级控制点",
    }

    update_point = Point(**update_p1)

    manager.update_point(update_point, store.points)
    rect = manager.Rect(382000, 2500000, 382500, 2500500)
    filtered_points = manager.search_point_by_rectangle(rect, store.points)
    if filtered_points:
        print(filtered_points[:2])

    store.save("csv")

    height_filtered_points = manager.search_point_by_height(
        20, 20.005, point_dict=store.points
    )
    print("height_filtered_points", height_filtered_points)


if __name__ == "__main__":
    main()
