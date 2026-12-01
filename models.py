import json
from dataclasses import asdict, dataclass


@dataclass
class Point:
    name: str
    x: float
    y: float
    z: float
    description: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)

    def to_json(self, *, ensure_ascii: bool = False, indent: int | None = None) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=ensure_ascii, indent=indent)


if __name__ == "__main__":
    s = {
        "name_": "GPS_test00001",
        "xx": 382880.00060895196,
        "y": 2500181.477408082,
        "z": 24.60752205629305,
        "description": "一级控制点",
    }

    p = Point(**s)

    print(p.to_dict())
