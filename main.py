import manager
from storage import Storage


def main():
    s = {
        "name": "GPS001",
        "x": 382000.123,
        "y": 2500000.456,
        "z": 35.68,
        "description": "一级控制点",
    }
    point_dict = manager.create_point(s, {})

    store = Storage()
    store.save_points(point_dict)


if __name__ == "__main__":
    main()
