from collections import Counter
from random import Random

import networkx as nx
from scipy.optimize import linear_sum_assignment

from .frontend import Circuit
from .hardware import Hardware
from .routing import NoRoute


def placement(h: Hardware, c: Circuit, strategy: str, seed: int) -> tuple[str, ...]:
    pool = h.storage()
    if len(pool) < c.n:
        raise NoRoute("insufficient storage")
    if strategy == "random":
        Random(seed).shuffle(pool)
    elif strategy == "interaction":
        links = nx.Graph()
        links.add_nodes_from(range(c.n))
        links.add_weighted_edges_from(
            (a, b, w)
            for (a, b), w in Counter(
                tuple(sorted(g.qubits)) for g in c.gates if g.kind == "cz"
            ).items()
        )
        work = [k for k in h.traps if h.permits(k, "cz")]
        if work:
            # First cluster heavy neighbors, then solve a linear access-cost surrogate.
            order = []
            remaining = set(links)
            while remaining:

                def score(q):
                    affinity = (
                        links.get_edge_data(order[-1], q, {}).get("weight", 0) if order else 0
                    )
                    return (affinity, links.degree(q, weight="weight"), -q)

                q = max(remaining, key=score)
                order.append(q)
                remaining.remove(q)
            dist = [min(h.d2(k, x) for x in work) ** 0.5 for k in pool]
            costs = [
                [
                    (1 + links.degree(q, weight="weight")) * d + abs(i - j)
                    for j, d in enumerate(dist)
                ]
                for i, q in enumerate(order)
            ]
            rows, cols = linear_sum_assignment(costs)
            result = [""] * c.n
            for i, j in zip(rows, cols):
                result[order[i]] = pool[j]
            return tuple(result)
    elif strategy != "sequential":
        raise ValueError("unknown placement")
    return tuple(pool[: c.n])
