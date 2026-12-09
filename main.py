"""Exact 0/1 knapsack solver.

Reads one batch file holding T cases and writes one answer line per case.

Graded run (no arguments): reads the single ``*.in`` file in the input
directory and writes its answers to ``<name>.out`` in the output
directory. The directories come from ``MAKEFUN_INPUT_DIR`` and
``MAKEFUN_OUTPUT_DIR`` when set, else ``/input`` and ``/output``.

Local run (testing only): ``python3 main.py <infile> <outfile>``.

Per case the cheapest exact method is picked:
  * every usable item fits -> their total value;
  * meet in the middle       -> n <= 30 and cheaper than both DPs;
  * Pareto frontier          -> while the frontier stays small, else a DP;
  * DP over capacity         -> n * W is the smallest work;
  * DP over value            -> n * total value is the smallest work.

Python 3.13 standard library only. No network, no stdin, no stdout.
"""

import bisect
import os
import sys


def dp_capacity(items, W):
    """Max value with capacity W, items are (weight, value)."""
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a >= b else b for a, b in
                  zip(dp[w:], map(v.__add__, dp[:W + 1 - w]))]
    return dp[W]


def dp_value(items, W, total_value):
    """Max value with capacity W, via min-weight-for-value DP."""
    INF = 10 ** 30
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b else b for a, b in
                  zip(dp[v:], map(w.__add__, dp[:total_value + 1 - v]))]
    best = 0
    for value, weight in enumerate(dp):
        if weight <= W and value > best:
            best = value
    return best


def _subsets(part, W):
    sums = [(0, 0)]
    for w, v in part:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    return sums


def meet_in_middle(items, W):
    """Max value with capacity W, exact, for n <= 30."""
    half = len(items) // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        i = bisect.bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def frontier_value(items, W):
    """Max value via the Pareto frontier, or None when it grows too big.

    Keeps the list of (weight, value) pairs no other pair beats, merged
    item by item. Aborts (returns None) once the frontier or the work
    spent on it passes a budget, so the caller can fall back to a DP.
    """
    pairs = [(0, 0)]
    work = 0
    for w, v in items:
        work += len(pairs)
        if len(pairs) > 800 or work > 60000:
            return None
        new = [(pw + w, pv + v) for pw, pv in pairs if pw + w <= W]
        merged = []
        i = j = 0
        lp, ln = len(pairs), len(new)
        while i < lp and j < ln:
            if pairs[i][0] <= new[j][0]:
                merged.append(pairs[i])
                i += 1
            else:
                merged.append(new[j])
                j += 1
        merged.extend(pairs[i:])
        merged.extend(new[j:])
        pruned = []
        best = -1
        for pw, pv in merged:
            if pv > best:
                best = pv
                pruned.append((pw, pv))
        pairs = pruned
    return pairs[-1][1]


def solve_case(W, items):
    """Max total value of a subset of items with total weight at most W."""
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    m = len(usable)
    cap_cost = m * W
    val_cost = m * total_v
    if m <= 30:
        mitm_cost = 1 << (m // 2 + 1)
        if mitm_cost < cap_cost and mitm_cost < val_cost:
            return meet_in_middle(usable, W)
    ans = frontier_value(usable, W)
    if ans is not None:
        return ans
    if cap_cost <= val_cost:
        return dp_capacity(usable, W)
    return dp_value(usable, W, total_v)


def solve_all(data):
    """Parse the whole batch and return the answer lines."""
    nums = list(map(int, data.split()))
    pos = 0
    total = len(nums)
    if total == 0:
        return []
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        if pos + 1 >= total:
            break
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        out.append(str(solve_case(W, items)))
    return out


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        names = sorted(fn for fn in os.listdir(in_dir) if fn.endswith(".in"))
        in_path = os.path.join(in_dir, names[0])
        out_path = os.path.join(out_dir, names[0][:-3] + ".out")
        os.makedirs(out_dir, exist_ok=True)
    with open(in_path, "rb") as fh:
        data = fh.read()
    lines = solve_all(data)
    with open(out_path, "w", encoding="ascii") as fh:
        fh.write("\n".join(lines))
        if lines:
            fh.write("\n")


if __name__ == "__main__":
    main(sys.argv)
