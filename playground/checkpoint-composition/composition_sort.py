"""Comparison sorting of distinct records with prescribed physical checkpoints."""
from dataclasses import dataclass
from heapq import heapify, heappop, heappush
from collections.abc import Sequence


@dataclass
class Counts:
    comparisons: int = 0  # key comparisons, including finding separators
    writes: int = 0        # full-record assignments to original array slots

    def less(self, x, y):
        self.comparisons += 1
        return x < y


def _merge_streams(streams, less):
    """Merge already sorted index lists. Lengths determine the binary merge tree."""
    queue = [(len(stream), i, stream) for i, stream in enumerate(streams) if stream]
    heapify(queue)
    serial = len(streams)
    while len(queue) > 1:
        _, _, left = heappop(queue)
        _, _, right = heappop(queue)
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if less(right[j], left[i]):
                merged.append(right[j])
                j += 1
            else:
                merged.append(left[i])
                i += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        heappush(queue, (len(merged), serial, merged))
        serial += 1
    return queue[0][2] if queue else []


def _apply_cycles(values, slots, source_at, counts):
    """source_at[d] is the old local slot of the record destined for local slot d."""
    for start in range(len(slots)):
        if source_at[start] == start:
            continue
        held = values[slots[start]]
        dest = start
        while True:
            source = source_at[dest]
            source_at[dest] = dest
            counts.writes += 1
            if source == start:
                values[slots[dest]] = held
                break
            values[slots[dest]] = values[slots[source]]
            dest = source


def nested_sort(values, nodes, checkpoint=None):
    """Leaves 0..n-1 are slots. Node n+i merges the live children listed in nodes[i].

    Validates the whole plan before moving records. A callback receives the completed
    node ID and current array. Children can occupy arbitrary interleaved positions.
    """
    n = len(values)
    nodes = [tuple(group) for group in nodes]
    available = [True]*n
    for group in nodes:
        if len(group) < 2:
            raise ValueError("a genuine merge needs at least two children")
        for child in group:
            if not 0 <= child < len(available) or not available[child]:
                raise ValueError("child must be live and used once")
            available[child] = False
        available.append(True)
    if sum(available) != min(1, n):
        raise ValueError("plan must end with a single block")
    lists = [[i] for i in range(n)]
    local_index = [0]*n
    counts = Counts()
    for node, group in enumerate(nodes, n):
        children = [lists[c] for c in group]
        slots = _merge_streams(children, int.__lt__)
        for index, slot in enumerate(slots):
            local_index[slot] = index
        by_key = _merge_streams(children, lambda a,b: counts.less(values[a], values[b]))
        _apply_cycles(values, slots, [local_index[src] for src in by_key], counts)
        for c in group:
            lists[c] = None
        lists.append(slots)
        if checkpoint:
            checkpoint(node, values)
    return counts


def _choose_order(values, slots, streams, counts):
    """Try insertion on indices up to the available merge budget."""
    m = len(slots)
    limit = sum(len(s)*((m-1)//len(s)).bit_length() for s in streams)
    order = list(range(m))
    shifts = 0
    for j in range(1,m):
        source = order[j]
        dest = j
        while dest and counts.less(values[slots[source]],values[slots[order[dest-1]]]):
            if shifts == limit:
                return _merge_streams(streams, lambda a,b: counts.less(values[slots[a]],values[slots[b]]))
            order[dest] = order[dest-1]
            shifts += 1
            dest -= 1
        order[dest] = source
    return order


def partition_sort(values, stages, checkpoint=None):
    """Run explicit (possibly crossing) partitions, combining insertion and merge.

    stages is a re-iterable sequence. Each partition lists nonempty blocks of
    strictly increasing slot IDs, covering the array once. A final full block
    gives a global sort. The input plan is read-only and validated before work.
    """
    n = len(values)
    if not isinstance(stages, Sequence):
        raise ValueError("provide the stage list as a sequence")
    seen = [-1]*n
    for t,blocks in enumerate(stages):
        if not isinstance(blocks, Sequence):
            raise ValueError("provide each partition as a sequence")
        size = 0
        for slots in blocks:
            if not isinstance(slots, Sequence) or not len(slots):
                raise ValueError("blocks must be nonempty")
            previous = -1
            for pos in slots:
                if not isinstance(pos,int) or not previous < pos < n or seen[pos] == t:
                    raise ValueError("invalid or repeated slot")
                seen[pos] = t
                previous = pos
                size += 1
        if size != n:
            raise ValueError("partition must cover every slot")
    labels = list(range(n))
    bucket = [None]*n
    counts = Counts()
    for t,blocks in enumerate(stages):
        for new_label,slots in enumerate(blocks):
            touched = []
            for i,pos in enumerate(slots):
                old_label = labels[pos]
                if bucket[old_label] is None:
                    bucket[old_label] = []
                    touched.append(old_label)
                bucket[old_label].append(i)
                labels[pos] = new_label
            if len(touched) > 1:
                order = _choose_order(values,slots,[bucket[j] for j in touched],counts)
                _apply_cycles(values,slots,order,counts)
            for j in touched:
                bucket[j] = None
        if checkpoint:
            checkpoint(t,values)
    return counts


def _components(values, counts):
    """All proper cuts where every key to the left is smaller than every key to the right."""
    n = len(values)
    if not n:
        return []
    suffix_min = [n-1]*n
    for i in range(n-2, -1, -1):
        j = suffix_min[i+1]
        suffix_min[i] = i if counts.less(values[i], values[j]) else j
    parts = []
    lo = maximum = 0
    for i in range(n-1):
        if i != maximum and counts.less(values[maximum], values[i]):
            maximum = i
        if counts.less(values[maximum], values[suffix_min[i+1]]):
            parts.append((lo,i+1))
            lo = maximum = i+1
    parts.append((lo,n))
    return parts


def _gaps(n):
    """Gap and certified stream stride, in increasing gap order."""
    # Build the two increasing lists and merge in linear time in their lengths.
    powers = []
    h = 1
    while h < n:
        powers.append((h,2))
        h *= 2
    triples = []
    h = 6
    while h < n:
        triples.append((h,3))
        h *= 3
    return _merge_streams([powers,triples], lambda a,b: a[0] < b[0])


def shell_merge_sort(values, checkpoint=None):
    """Same physical checkpoints as ordinary insertion on _gaps(n) in decreasing order."""
    n = len(values)
    counts = Counts()
    schedule = _gaps(n)
    work = [[] for _ in schedule]
    for lo,hi in _components(values, counts):
        if hi-lo < 2:
            continue
        # Every nonterminal gap is even. A 2-sorted component survives all of them.
        if all(not counts.less(values[i],values[i-2]) for i in range(lo+2,hi)):
            work[0].append((lo,hi))
            continue
        for t,(h,_) in enumerate(schedule):
            if h >= hi-lo:
                break
            work[t].append((lo,hi))
    for t in range(len(schedule)-1,-1,-1):
        h, stride = schedule[t]
        for lo,hi in work[t]:
            for start in range(lo,min(lo+h,hi-h)):
                slots = range(start,hi,h)
                streams = [list(range(j,len(slots),stride)) for j in range(min(stride,len(slots)))]
                order = _merge_streams(streams, lambda a,b: counts.less(values[slots[a]],values[slots[b]]))
                _apply_cycles(values, slots, order, counts)
        if checkpoint:
            checkpoint(h,values)
    return counts
