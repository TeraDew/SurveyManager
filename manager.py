from models import Point


def create_point(d: dict, point_dict: dict[str, Point]):
    if not isinstance(point_dict, dict):
        raise TypeError(
            f"point_dict 期望是 dict，实际收到 {type(point_dict).__name__}: {point_dict!r}"
        )
    try:
        p = Point(**d)
        if p.name not in point_dict:
            point_dict.update({p.name: p})
            return point_dict
        else:
            print(f"{p.name} already exsits.")
            raise KeyError
    except KeyError as e:
        print(e)

    # finally:
    #     pass
    # except Exception as e:
    #     print(e)


def read_point(name, point_dict: dict[str, Point]):

    if point := point_dict.get(name):
        return point
    else:
        return None


def update_point(point: Point, point_dict: dict[str, Point]):
    if point.name in point_dict:
        point_dict.update({point.name: point})
    else:
        raise KeyError()


def delete_point(name: str, point_dict: dict[str, Point]):
    point_dict.pop(name)


from collections import namedtuple

Rect = namedtuple("Rect", ["blx", "bly", "urx", "ury"])


def search_point_by_rectangle(rect: Rect, point_dict: dict[str, Point]):
    filterd_points: list[Point] = []
    for v in point_dict.values():
        if rect.blx <= v.x <= rect.urx and rect.bly <= v.y <= rect.ury:
            filterd_points.append(v)
    return filterd_points


def search_point_by_height(max_height, min_height, point_dict: dict[str, Point]):
    if min_height>max_height:
        max_height,min_height=(min_height,max_height)
        
    points = [x for x in point_dict.values() if (min_height <= x.z <= max_height)]
    return points


if __name__ == "__main__":
    ps = search_point_by_height(1, 2, {})
    print(ps)
