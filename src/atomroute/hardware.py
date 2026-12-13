"""Versioned, directed synthetic architecture."""

from math import isqrt
from typing import Literal, Self

from pydantic import PositiveInt, model_validator

from .core import Record

GateName = Literal["rx", "rz", "cz", "measure", "barrier"]
Point = tuple[int, int]


class Zone(Record):
    kind: Literal["storage", "interaction", "readout", "buffer"]
    capacity: PositiveInt
    gates: tuple[GateName, ...]
    move: bool = True


class Trap(Record):
    xy: Point
    zone: str
    available: bool = True
    gates: tuple[GateName, ...] | None = None
    kind: Literal["abstract", "static", "buffer", "readout"] = "abstract"


class Edge(Record):
    src: str
    dst: str
    duration: PositiveInt
    enabled: bool = True
    controls: tuple[str, ...] = ()


class Hardware(Record):
    schema_version: Literal[1] = 1
    name: str
    provenance: Literal["synthetic", "user-provided", "literature"]
    description: str
    distance: Literal["nm"]
    time: Literal["ns"]
    coordinates: Literal["cartesian"] = "cartesian"
    model: Literal["discrete", "geometric", "lane", "aod"]
    beams: tuple[tuple[int, int], ...] = ()
    spacing: PositiveInt = 1
    transfer: PositiveInt = 1
    zones: dict[str, Zone]
    traps: dict[str, Trap]
    edges: tuple[Edge, ...]
    capacity: dict[str, PositiveInt]
    durations: dict[GateName, PositiveInt]
    clearance: PositiveInt
    interaction: PositiveInt
    spectator: PositiveInt
    speed: PositiveInt
    measurement: Literal["consume-and-hold"] = "consume-and-hold"
    illumination: Literal["local"] = "local"

    @model_validator(mode="after")
    def check(self) -> Self:
        if not self.traps or not self.name or not self.storage():
            raise ValueError("need named architecture and available storage")
        if not {"move", *self.durations} <= self.capacity.keys():
            raise ValueError("missing resource capacity")
        if len({t.xy for t in self.traps.values()}) != len(self.traps):
            raise ValueError("duplicate coordinates")
        for z in self.zones.values():
            if not set(z.gates) <= self.durations.keys() or (
                "cz" in z.gates and z.kind != "interaction"
            ):
                raise ValueError("unsupported zone gate")
        for k, t in self.traps.items():
            if (
                not k
                or t.zone not in self.zones
                or not set(t.gates or ()) <= set(self.zones[t.zone].gates)
            ):
                raise ValueError(f"invalid trap {k}")
        if self.model == "aod" and (
            not self.beams
            or len(set(self.beams)) != len(self.beams)
            or not {"load", "unload"} <= self.capacity.keys()
        ):
            raise ValueError("need distinct AOD intersections and transfer resources")
        seen = set()
        for e in self.edges:
            key = e.src, e.dst
            if key in seen or e.src == e.dst or not set(key) <= self.traps.keys():
                raise ValueError(f"bad edge {key}")
            if len(set(e.controls)) != len(e.controls) or not set(
                e.controls
            ) <= self.capacity.keys() - {"move"}:
                raise ValueError("invalid controls")
            if self.d2(*key) > (e.duration * self.speed) ** 2:
                raise ValueError("edge exceeds speed")
            if self.model == "lane" and sum(r.startswith("lane:") for r in e.controls) != 1:
                raise ValueError("lane primitive needs exactly one lane")
            seen.add(key)
        return self

    def storage(self) -> list[str]:
        return [
            k
            for k, t in sorted(self.traps.items())
            if t.available and t.zone in self.zones and self.zones[t.zone].kind == "storage"
        ]

    def permits(self, site: str, kind: str) -> bool:
        t = self.traps[site]
        return t.available and (
            kind == "barrier" or kind in (self.zones[t.zone].gates if t.gates is None else t.gates)
        )

    def d2(self, a: str, b: str) -> int:
        return sum((x - y) ** 2 for x, y in zip(self.traps[a].xy, self.traps[b].xy))


def travel(d2: int, speed: int) -> int:
    """Exact ceiling of sqrt(d2)/speed for distinct sites."""
    return 1 + isqrt(d2 - 1) // speed


def zoned(n: int = 2, pairs: int = 1, movers: int = 1, speed: int = 2000) -> Hardware:
    """Synthetic array, independent straight segments between the two rows."""

    def row(i: int) -> int:
        return 16000 * (i // 2) + 4000 * (i % 2)

    traps = {f"s{i:03}": Trap(xy=(row(i), 0), zone="store") for i in range(n)}
    traps.update({f"i{i:03}": Trap(xy=(row(i), 10000), zone="work") for i in range(2 * pairs)})
    edges = []
    for a, ta in traps.items():
        for b, tb in traps.items():
            if ta.zone != tb.zone:
                d2 = sum((x - y) ** 2 for x, y in zip(ta.xy, tb.xy))
                edges.append(Edge(src=a, dst=b, duration=travel(d2, speed)))
    return Hardware(
        name=f"zoned-{n}-{pairs}",
        provenance="synthetic",
        description="Synthetic clock and geometry, no device calibration",
        distance="nm",
        time="ns",
        model="discrete",
        speed=speed,
        traps=traps,
        edges=tuple(edges),
        zones={
            "store": Zone(kind="storage", capacity=n, gates=("rx", "rz", "measure")),
            "work": Zone(kind="interaction", capacity=2 * pairs, gates=("rx", "rz", "cz")),
        },
        durations=dict(rx=2, rz=1, cz=4, measure=3, barrier=1),
        capacity=dict(move=movers, rx=n, rz=n, measure=n, cz=pairs, barrier=n),
        clearance=100,
        interaction=4500,
        spectator=5000,
    )
