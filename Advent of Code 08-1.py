#Advent of Code Day 8 - Part 1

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
        
#print(nodes)

steps = 0
idx = next(n for n, (x, *_) in enumerate(nodes) if x == "AAA")
current_node = nodes[idx]
while True:
    
    for c in directions:
        i = 0
        if c == "L":
            i = 1
        if c == "R":
            i = 2
        
        next_node = current_node[i]
        idx = next(n for n, (x, *_) in enumerate(nodes) if x == next_node)        

        print("Nodes =", current_node[0], "->", next_node)
        current_node = nodes[idx]
        steps += 1
        
        if current_node[0] == "ZZZ":
            print("# of steps to ZZZ =", steps)
            exit(0)