import hashlib
import json
from pathlib import Path
from typing import Self

from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True, allow_inf_nan=False)

    @classmethod
    def read(cls, path: str | Path) -> Self:
        raw = Path(path).read_bytes()

        def distinct(pairs):
            result = {}
            for key, value in pairs:
                if key in result:
                    raise ValueError(f"duplicate JSON key {key}")
                result[key] = value
            return result

        json.loads(raw, object_pairs_hook=distinct)
        return cls.model_validate_json(raw)

    def digest(self) -> str:
        return sha(canonical(self.model_dump(mode="json")).encode())

    def write(self, path: str | Path) -> None:
        save(path, self.model_dump(mode="json"))


def canonical(data: object) -> str:
    return json.dumps(data, sort_keys=True, allow_nan=False, separators=(",", ":"))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def save(path: str | Path, data: object) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n").encode())
