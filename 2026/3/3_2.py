def solve(text):
    grid = text.strip().splitlines()
    count = 0
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if grid[x][y] != "#":
                continue
            # (dx, dy) is one side of the square; dy = 0 is the part 1 case.
            # dx >= 1 and dy >= 0 picks exactly one side per square, so none is counted twice.
            for dx in range(1, len(grid)):
                for dy in range(0, len(grid)):
                    if checksquare(grid, x, y, dx, dy):
                        count += 1
    return count

def checksquare(grid, x1, y1, dx, dy):
    # Walk around the square by turning the side (dx, dy) 90 degrees each time
    corners = [(x1 + dx, y1 + dy), (x1 + dx - dy, y1 + dy + dx), (x1 - dy, y1 + dx)]
    for x, y in corners:
        if x < 0 or y < 0 or x >= len(grid) or y >= len(grid[0]):
            return False
        if grid[x][y] != "#":
            return False
    return True


assert solve("#...#\n.....\n.....\n.....\n#...#") == 1
assert solve(".#...\n....#\n.....\n#....\n...#.") == 1
assert solve("..#..\n.....\n#...#\n.....\n..#..") == 1
assert solve("....#..\n.......\n#......\n.......\n......#\n.......\n..#....") == 1
assert solve("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#") == 6
assert solve("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..") == 6
assert solve("#.###\n.##.#\n##.##\n.#.#.\n.##.#") == 5
assert solve("#######\n#######\n#######\n#######\n#######\n#######\n#######") == 196

with open("input.txt") as fp:
    print(solve(fp.read().strip()))
