"""Exact checks for the nested write bound and the Shell checkpoint implementation."""
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial
from random import Random
from statistics import median
from time import perf_counter_ns
import argparse

from composition_sort import Counts, nested_sort, partition_sort, shell_merge_sort


def ordinary_checkpoints(values, callback=None):
    counts = Counts()
    n = len(values)
    gaps = set()
    for first, ratio in ((1,2),(6,3)):
        h = first
        while h < n:
            gaps.add(h)
            h *= ratio
    for h in sorted(gaps, reverse=True):
        for i in range(h,n):
            key = values[i]
            j = i
            while j >= h and counts.less(key,values[j-h]):
                values[j] = values[j-h]
                counts.writes += 1
                j -= h
            if i != j:
                values[j] = key
                counts.writes += 1
        if callback:
            callback(h,values)
    return counts


def check_shell(order):
    ordinary = []
    ordinary_checkpoints(list(order),lambda h,a: ordinary.append((h,tuple(a))))
    before = tuple(order)
    needed = 0
    seen = []
    def observe(h,a):
        nonlocal before,needed
        current = tuple(a)
        seen.append((h,current))
        needed += sum(x!=y for x,y in zip(before,current))
        before = current
    a = list(order)
    counts = shell_merge_sort(a,observe)
    assert seen == ordinary and a == sorted(order) and counts.writes == needed


def binomial(n,r):
    return comb(n,r) if 0<=r<=n else 0


def changed_mean(children,m):
    fixed = Fraction(0)
    for child in children:
        a = len(child)
        for j,pos in enumerate(child):  # zero-based child rank and physical parent slot
            count = binomial(pos,j)*binomial(m-1-pos,a-1-j)
            fixed += Fraction(count,comb(m,a))
    return m-fixed


def layouts(n):
    blocks = []
    def rec(i):
        if i==n:
            if len(blocks)>1:
                yield tuple(tuple(b) for b in blocks)
            return
        for block in blocks:
            block.append(i)
            yield from rec(i+1)
            block.pop()
        blocks.append([i])
        yield from rec(i+1)
        blocks.pop()
    yield from rec(0)


def verify_layouts():
    total = 0
    for m in range(2,9):
        positions = tuple(range(m))
        # Independent enumeration of all possible rank subsets for each child.
        fixed = {}
        for a in range(1,m):
            for old in combinations(positions,a):
                matches = sum(sum(x==y for x,y in zip(old,new)) for new in combinations(positions,a))
                fixed[old] = Fraction(matches,comb(m,a))
        for parts in layouts(m):
            moved = changed_mean(parts,m)
            assert moved == m-sum(fixed[b] for b in parts)
            assert 4*moved >= m
            total += 1
    for m in range(2,101):
        pos = m//2
        big = tuple(i for i in range(m) if i!=pos)
        assert changed_mean((big,(pos,)),m) == Fraction(m*m//4+m-1,m)
    return total


def verify_tree(n,nodes):
    children = [tuple([i]) for i in range(n)]
    theory = Fraction(0)
    for group in nodes:
        slots = sorted(i for c in group for i in children[c])
        local = {v:j for j,v in enumerate(slots)}
        parts = [[local[v] for v in children[c]] for c in group]
        theory += changed_mean(parts,len(slots))
        children.append(slots)
    total = 0
    for order in permutations(range(n)):
        reference = list(order)
        pointwise = 0
        def observe(node,state):
            nonlocal pointwise
            slots = children[node]
            new = sorted(reference[j] for j in slots)
            for j,v in zip(slots,new):
                pointwise += (reference[j]!=v)
                reference[j] = v
            assert reference == state
        a = list(order)
        counts = nested_sort(a,nodes,observe)
        assert counts.writes == pointwise and a == sorted(order)
        total += counts.writes
    assert Fraction(total,factorial(n)) == theory
    return theory


def check_partitions(order,stages):
    reference = list(order)
    needed = 0
    def observe(t,state):
        nonlocal needed
        for slots in stages[t]:
            target = sorted(reference[j] for j in slots)
            for j,key in zip(slots,target):
                needed += key != reference[j]
                reference[j] = key
        assert state == reference
    data = list(order)
    counts = partition_sort(data,stages,observe)
    assert counts.writes == needed and data == reference


def check_crossing():
    checks = 0
    for n in (2,3,4):
        full = (tuple(range(n)),)
        partitions = list(layouts(n))+[full]
        for a in partitions:
            for b in partitions:
                for order in permutations(range(n)):
                    check_partitions(order,[a,b,full])
                    checks += 1
    for n in (32,65):
        # The final block must abandon the insertion attempt on these two long runs.
        check_partitions([v for i in range(n//2) for v in (n//2+i,i)]+
                         ([n-1] if n%2 else []),
                         [[range(0,n,2),range(1,n,2)], [range(n)]])
        checks += 1
    return checks


def timings(order):
    methods = (ordinary_checkpoints,shell_merge_sort,list.sort)
    samples = [[] for _ in methods]
    for rep in range(7):
        for offset in range(len(methods)):
            j = (rep+offset)%len(methods)
            a = order.copy()
            start = perf_counter_ns()
            methods[j](a)
            samples[j].append((perf_counter_ns()-start)/1_000_000)
            assert a == list(range(len(a)))
    return tuple(round(median(v),3) for v in samples)


def main(with_timing=False):
    total = verify_layouts()
    crossing = check_crossing()
    trees = [
        (6,[(0,2,4),(1,3,5),(6,7)]),
        (7,[(1,4),(0,3,5),(7,2),(9,8,6)]),
        (7,[(2,5),(7,1),(8,6),(9,0),(10,4),(11,3)])
    ]
    means = [str(verify_tree(n,t)) for n,t in trees]
    checks = 0
    for n in range(9):
        for order in permutations(range(n)):
            check_shell(order)
            checks += 1
    rng = Random(20261126)
    for n in (9,17,33,65,127,256):
        for _ in range(20):
            order = list(range(n))
            rng.shuffle(order)
            check_shell(order)
            checks += 1
    print(f"{total} layouts; nested expected writes {means}; {checks} full Shell traces; "
          f"{crossing} general partition traces.")
    n = 4096
    cases = {"sorted":list(range(n)), "adjacent swaps":[i^1 for i in range(n)],
             "parity split":[v for i in range(n//2) for v in (n//2+i,i)]}
    shuffled = list(range(n))
    rng = Random(20261126)
    rng.shuffle(shuffled)
    cases["seeded shuffle (one input)"] = shuffled
    for label,order in cases.items():
        a,b = order.copy(),order.copy()
        c = ordinary_checkpoints(a)
        d = shell_merge_sort(b)
        assert a == b == list(range(n))
        print(f"{label}: ordinary ({c.comparisons}, {c.writes}); hybrid ({d.comparisons}, {d.writes})")
        if with_timing:
            print(f"  median ms (ordinary, hybrid, CPython list.sort): {timings(order)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--timing", action="store_true")
    main(parser.parse_args().timing)
