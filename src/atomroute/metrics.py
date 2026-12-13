from math import sqrt

from .frontend import Circuit
from .hardware import Hardware
from .physical import Schedule
from .validation import require


def metrics(h: Hardware, c: Circuit, s: Schedule) -> dict:
    require(h, c, s)
    moves = [o for o in s.ops if o.kind == "move"]
    return dict(
        makespan_ns=s.span,
        moves=len(moves),
        distance_um=sum(sqrt(h.d2(o.src, o.dst)) for o in moves) / 1000,
        gate_count=len(c.gates),
    )
