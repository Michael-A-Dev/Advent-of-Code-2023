#Advent of Code Day 8 - Part 2

import math

def LCMCheck(node, node_list, directions):
    complete = False
    start_node = node
    first_run = 0
    steps = 0
    while not complete:
        for c in directions:
            i = 0
            if c == "L":
                i = 1
            if c == "R":
                i = 2
            
            next_node = node[i]
            idx = next(n for n, (x, *_) in enumerate(node_list) if x == next_node)        

            node = node_list[idx]
            steps += 1
        
            if node[0][-1] == "Z":
                print(start_node[0], "->", node[0], "steps:", steps)
                if node == start_node:
                    if first_run == steps:
                        return steps
                    else:
                        return 0
                first_run = steps
                start_node = node
                steps = 0

filename = input("What file to process?")

directions = ""
nodes = []
with open(filename) as file:
    first_line = True
    for line in file:
        if not line.strip():
            continue
        
        if first_line:
            directions = line.rstrip()
            first_line = False
            continue
        
        n = line[0:3]
        l = line[7:10]
        r = line[12:15]
        nodes.append((n, l, r))
        
steps = []
start_nodes = [x for x in nodes if x[0][-1] == "A"]

for s in start_nodes:
    steps.append(LCMCheck(s, nodes, directions))
    
lcm = math.lcm(*steps)

print("The paths all hit ??Z at =", lcm)