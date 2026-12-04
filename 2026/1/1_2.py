import math
from collections import Counter

with open("input.txt") as fp:
    counts = Counter(map(int, fp.read().split()))

ranked = [id_ for id_, _ in counts.most_common()]  # most → least common

print("Part 2:", math.prod(ranked[-3:]))