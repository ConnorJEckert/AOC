

path = ['r', 'o', 'y', 'g', 'b', 'v']
cur_indx = 0
dist = 0
sum = 0

with open("input.txt") as fp:
    line = fp.read().strip()
    instrs = [c for c in line]
    for instruct in instrs:
        cur_indx += 1 
        cur_indx = cur_indx % 6
        dist = 1
        while instruct != path[cur_indx]:
            cur_indx += 1
            cur_indx = cur_indx % 6
            dist += 1
        sum += dist 

print(sum)
