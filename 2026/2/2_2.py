from collections import Counter

path = ['r', 'o', 'y', 'g', 'b', 'v']


def solve(program):
    counts = Counter(program)
    cur_indx = 0
    total = 0
    for _ in range(len(program)):
        for back in range(6):
            target = (cur_indx - back) % 6
            if counts[path[target]] > 0:
                counts[path[target]] -= 1
                total += 6 - back
                cur_indx = target
                break
    return total


assert solve("rybryb") == 32
assert solve("vrvbvg") == 33
assert solve("groovyyoyo") == 55
assert solve("roygbvroygbvroygbv") == 103

with open("input.txt") as fp:
    print(solve(fp.read().strip()))
