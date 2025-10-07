from enum import Enum


class ClockRelation(Enum):
    HAPPENS_BEFORE = "→"
    CONCURRENT = "‖"
    EQUAL = "="


class VectorClock:
    def __init__(self, node_id: str):
        self.node_id = node_id
        self.clock = {node_id: 0}

    def increment(self):
        """Increment this node's counter for a new local event."""
        self.clock[self.node_id] = self.clock.get(self.node_id, 0) + 1

    def update(self, other):
        """Merge this vector clock with another VectorClock or dict."""
        if isinstance(other, VectorClock):
            other_clock = other.clock
        elif isinstance(other, dict):
            other_clock = other
        else:
            raise TypeError("update() expects a dict or VectorClock")

        for node, time in other_clock.items():
            self.clock[node] = max(self.clock.get(node, 0), time)

    def compare(self, other):
        """Compare this vector clock with another (dict or VectorClock)."""
        if isinstance(other, VectorClock):
            other_clock = other.clock
        elif isinstance(other, dict):
            other_clock = other
        else:
            raise TypeError("compare() expects a dict or VectorClock")

        self_bigger = False
        other_bigger = False
        all_nodes = set(self.clock.keys()) | set(other_clock.keys())

        for node in all_nodes:
            a = self.clock.get(node, 0)
            b = other_clock.get(node, 0)
            if a < b:
                other_bigger = True
            elif a > b:
                self_bigger = True

        if self_bigger and not other_bigger:
            return ClockRelation.HAPPENS_BEFORE
        elif other_bigger and not self_bigger:
            return ClockRelation.HAPPENS_BEFORE
        elif self_bigger and other_bigger:
            return ClockRelation.CONCURRENT
        else:
            return ClockRelation.EQUAL

    def serialize(self):
        """Return clock as plain dict (for JSON)."""
        return dict(self.clock)

    def __repr__(self):
        return f"VC({self.clock})"