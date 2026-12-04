def solve(text):
    grid = text.strip().splitlines()
    count = 0
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if grid[x][y] != "#":
                continue
            for s in range(1, len(grid)):
                if checksquare(grid, x, y, s):
                    count += 1
    return count

def checksquare(grid, x1, y1, s):
    if x1 + s >= len(grid) or y1 + s >= len(grid[0]):
        return False
    return grid[x1+s][y1] == "#" and grid[x1][y1+s] == "#" and grid[x1+s][y1+s] == "#"

assert solve("#...#\n.....\n.....\n.....\n#...#") == 1
assert solve(".#..#\n.....\n.....\n.#..#\n.....") == 1
assert solve(".....\n.....\n.##..\n.##..\n.....") == 1
assert solve("#.###\n.##.#\n##.##\n.#.#.\n.##.#") == 1
assert solve("#..#\n.##.\n.##.\n#..#") == 2
assert solve("#...#\n.....\n..#.#\n.....\n#.#.#") == 2
assert solve("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#") == 2
assert solve(".##..\n.##.#\n.....\n#.##.\n..##.") == 2
assert solve("#.#.#\n.....\n#.#.#\n.....\n#.#.#") == 5
assert solve("#####\n#####\n#####\n#####\n#####") == 30

with open("input.txt") as fp:
    print(solve(fp.read().strip()))
