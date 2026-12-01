import json
from dataclasses import asdict, dataclass


@dataclass
class Point:
    name: str
    x: float
    y: float
    z: float
    description: str

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self, *, ensure_ascii: bool = False, indent: int | None = None) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=ensure_ascii, indent=indent)
