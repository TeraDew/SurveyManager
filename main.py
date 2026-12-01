import random

import manager
from models import Point
from storage import Storage


def main():

    store = Storage()

    for i in range(10000):
        p1 = {
            "name": f"GPS_test00{i}",
            "x": random.uniform(382000, 383000),
            "y": random.uniform(2500000, 2501000),
            "z": random.uniform(20, 40),
            "description": "一级控制点",
        }

        manager.create_point(p1, store.points)

    store.save()

    print("points saved.")

    read_point = manager.read_point("GPS003", store.points)
    print(read_point)
    try:
        manager.delete_point("GPS004", store.points)
    except KeyError as e:
        print("error", e)

    update_p1 = {
        "name": "GPS_test003",
        "x": 382501.123,
        "y": 2500501.456,
        "z": 35.68,
        "description": "测试修改一级控制点",
    }

    update_point = Point(**update_p1)

    manager.update_point(update_point, store.points)
    rect = manager.Rect(382000, 2500000, 382500, 2500500)
    filterd_points = manager.search_point_by_rectangle(rect, store.points)
    if filterd_points:
        print(filterd_points[:2])

    store.save("csv")

    height_filterd_points = manager.search_point_by_height(
        20, 20.01, point_dict=store.points
    )
    print("height_filterd_points", height_filterd_points)


if __name__ == "__main__":
    main()
