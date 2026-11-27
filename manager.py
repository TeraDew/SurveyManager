import json

from models import Point


def create_point(d: dict, point_dict: dict[str:Point]):
    if not isinstance(point_dict, dict):
        raise TypeError(
            f"point_dict 期望是 dict，实际收到 {type(point_dict).__name__}: {point_dict!r}"
        )
    try:
        p = Point(**d)
        point_dict.update({p.name: p})
        return point_dict
    except KeyError as e:
        print(e)

    # finally:
    #     pass
    # except Exception as e:
    #     print(e)


def read_point(name, point_dict: dict[str:Point]):

    if point := point_dict.get(name):
        return point
    else:
        return None


def update_point(point: Point, point_dict: dict[str:Point]):

    point_dict.update({point.name: point})


def delete_point(point: Point, point_dict: dict[str:Point]):
    point_dict.pop(point.name)
