"""The wire format contains proposals, never acceptance flags."""

from typing import Literal

from pydantic import JsonValue, NonNegativeInt, PositiveInt

from .core import Record
from .hardware import GateName


class Op(Record):
    id: str
    kind: GateName | Literal["move", "wait", "load", "unload"]
    start: NonNegativeInt
    duration: PositiveInt
    atoms: tuple[int, ...]
    src: str | None = None
    dst: str | None = None
    gate: int | None = None
    params: tuple[float, ...] = ()
    bits: tuple[int, ...] = ()

    @property
    def end(self) -> int:
        return self.start + self.duration


class Schedule(Record):
    schema_version: Literal[1] = 1
    architecture: str
    circuit: str
    mapping: tuple[int, ...]
    initial: tuple[str, ...]
    method: str
    seed: int = 0
    config: dict[str, JsonValue] = {}
    producer: str = "atomroute-0.1"
    cost_version: Literal[1] = 1
    ops: tuple[Op, ...]

    @property
    def span(self) -> int:
        return max((o.end for o in self.ops), default=0) - min(
            (o.start for o in self.ops), default=0
        )


class Issue(Record):
    code: str
    severity: Literal["error"] = "error"
    operations: tuple[str, ...]
    atoms: tuple[int, ...]
    interval: tuple[int, int]
    resource: str | None = None
    expected: str
    observed: str
    repair: str


class Report(Record):
    status: Literal["VALID", "INVALID", "UNSUPPORTED", "INCONCLUSIVE", "TOOL_ERROR", "NOT_RUN"]
    profile: str
    issues: tuple[Issue, ...] = ()
    events: list[dict] = []


class Violation(Exception):
    def __init__(
        self,
        code: str,
        ops=(),
        expected="",
        observed="",
        resource=None,
        repair="review",
        atoms=(),
        interval=None,
    ):
        self.issue = Issue(
            code=code,
            operations=tuple(o.id for o in ops),
            atoms=tuple(atoms) or tuple(sorted({a for o in ops for a in o.atoms})),
            interval=interval
            or (max((o.start for o in ops), default=0), min((o.end for o in ops), default=0)),
            resource=resource,
            expected=str(code if expected == "" else expected),
            observed=str(observed),
            repair=repair,
        )
        super().__init__(self.issue.model_dump_json())
