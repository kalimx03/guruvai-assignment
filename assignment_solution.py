"""
Assignment Submission - Data Structures & Systems Design
Kalim Sayyed | kalim.sayyed03@gmail.com
"""

# ==========================================
# PROBLEM 1: LRU CACHE
# ==========================================

class _Node:
    """Doubly linked list node holding a key-value pair."""
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be a positive integer")
        self.capacity = capacity
        self.map = {}  # key -> _Node

        # Sentinel head and tail.
        self.head = _Node()
        self.tail = _Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    # -------- internal helpers --------
    def _remove(self, node: _Node) -> None:
        """Unlink a node from the list in O(1)."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node: _Node) -> None:
        """Insert node right after head (mark as most recently used)."""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    # -------- public API --------
    def get(self, key):
        if key not in self.map:
            return -1
        node = self.map[key]
        # Touched it -> move to front
        self._remove(node)
        self._add_to_front(node)
        return node.value

    def put(self, key, value) -> None:
        if key in self.map:
            # Update existing value and mark as recently used
            node = self.map[key]
            node.value = value
            self._remove(node)
            self._add_to_front(node)
            return

        # New key. Evict LRU first if we are at capacity.
        if len(self.map) >= self.capacity:
            lru_node = self.tail.prev
            self._remove(lru_node)
            del self.map[lru_node.key]

        new_node = _Node(key, value)
        self._add_to_front(new_node)
        self.map[key] = new_node


# ---- quick sanity check ----
if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    print(cache.get(1))  # 1
    cache.put(3, 3)      # evicts key 2
    print(cache.get(2))  # -1
    cache.put(4, 4)      # evicts key 1
    print(cache.get(1))  # -1
    print(cache.get(3))  # 3
    print(cache.get(4))  # 4


# ==========================================
# PROBLEM 2: EVENT SCHEDULER
# ==========================================

def can_attend_all(events):
    """
    Return True if a single person can attend every event without overlap.
    Adjacent events (end == next start) are NOT considered overlaps.
    """
    if not events:
        return True

    sorted_events = sorted(events, key=lambda e: e[0])

    for i in range(1, len(sorted_events)):
        prev_end = sorted_events[i - 1][1]
        curr_start = sorted_events[i][0]
        if curr_start < prev_end:  # strict <, adjacency is allowed
            return False

    return True


def min_rooms_required(events):
    """
    Minimum number of rooms needed so that every event can run.
    Two-pointer sweep over sorted start and end times.
    """
    if not events:
        return 0

    starts = sorted(e[0] for e in events)
    ends = sorted(e[1] for e in events)

    rooms_in_use = 0
    max_rooms = 0
    i = j = 0
    n = len(events)

    while i < n:
        if starts[i] < ends[j]:
            rooms_in_use += 1
            max_rooms = max(max_rooms, rooms_in_use)
            i += 1
        else:
            # A meeting ended -> a room is freed.
            rooms_in_use -= 1
            j += 1

    return max_rooms


# ---- quick sanity check ----
if __name__ == "__main__":
    print(can_attend_all([(9, 10), (10, 11), (11, 12)]))  # True
    print(can_attend_all([(9, 10), (9, 11)]))              # False

    print(min_rooms_required([(9, 10), (10, 11), (11, 12)]))  # 1
    print(min_rooms_required([(9, 11), (10, 12), (11, 13)]))  # 2
    print(min_rooms_required(
        [(1, 10), (2, 7), (3, 19), (8, 12), (10, 20), (11, 30)]
    ))  # 4