"""Construct proposals on an explicitly directed trap graph."""

from itertools import permutations

import networkx as nx

from .geometry import obstructed
from .hardware import Edge, Hardware, travel


class NoRoute(ValueError):
    """No path was found under this priority order."""


def graph(h: Hardware) -> nx.DiGraph:
    g = nx.DiGraph()
    g.add_nodes_from(k for k, t in h.traps.items() if t.available)
    for e in h.edges:
        if e.enabled and all(k in g and h.zones[h.traps[k].zone].move for k in (e.src, e.dst)):
            g.add_edge(e.src, e.dst, edge=e, weight=e.duration)
    return g


def slots(h: Hardware) -> list[tuple[str, str]]:
    return [
        (a, b)
        for a, b in permutations(sorted(k for k in h.traps if h.permits(k, "cz")), 2)
        if h.clearance**2 <= h.d2(a, b) <= h.interaction**2
    ]


def route(h: Hardware, g: nx.DiGraph, source: str, target: str, blocked: set[str]) -> list[Edge]:
    if source == target:
        return []

    def cost(a, b, attrs):
        # Only the set of occupied sites changes between searches on this graph.
        if "obstacles" not in attrs:
            p, q = h.traps[a].xy, h.traps[b].xy
            attrs["obstacles"] = frozenset(
                k for k, t in h.traps.items() if obstructed(p, q, t.xy, h.clearance)
            )
        if not attrs["obstacles"].isdisjoint(blocked):
            return None
        return attrs["weight"]

    if (
        g.has_edge(source, target)
        and cost(source, target, g[source][target]) is not None
        and g[source][target]["weight"] == travel(h.d2(source, target), h.speed)
    ):
        return [g[source][target]["edge"]]
    try:
        path = nx.dijkstra_path(g, source, target, weight=cost)
    except (nx.NetworkXNoPath, nx.NodeNotFound) as exc:
        raise NoRoute(f"unreachable {source} -> {target}") from exc
    return [g[a][b]["edge"] for a, b in zip(path, path[1:])]
