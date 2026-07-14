#Advent of Code Day 10 - Part 1

import numpy as np
import sys
sys.setrecursionlimit(30000)

def find_start_pipe(loc, pipe_map):
    valid_directions = find_valid_moves(loc, pipe_map)
    for c, d in pipe_dict.items():
        if set(d) == set(valid_directions):
            return c
    
def find_valid_moves(loc, pipe_map, prev=None):
    valid_moves = []
    possible_moves = pipe_dict[pipe_map[loc]]
    for x in possible_moves:
        next_loc = (loc[0] + x[0], loc[1] + x[1])
        next_char = pipe_map[next_loc]
        if 0 <= next_loc[0] <= pipe_map.shape[0] and 0 <= next_loc[1] <= pipe_map.shape[1]:
            if x == (0, 1) and (0, -1) in pipe_dict[next_char] and prev != (0, -1):
                valid_moves.append(x)
            if x == (0, -1) and (0, 1) in pipe_dict[next_char] and prev != (0, 1):
                valid_moves.append(x)
            if x == (1, 0) and (-1, 0) in pipe_dict[next_char] and prev != (-1, 0):
                valid_moves.append(x)
            if x == (-1, 0) and (1, 0) in pipe_dict[next_char] and prev != (1, 0):
                valid_moves.append(x)
    return valid_moves

def traverse_pipe(loc, pipe_map, path, previous=None):
    path.append(loc)
    valid_directions = find_valid_moves(loc, pipe_map, previous)
    move = valid_directions[0]
    next_loc = (loc[0] + move[0], loc[1] + move[1])
    if next_loc == path[0]:
        return path
    return traverse_pipe(next_loc, pipe_map, path, move)

pipe_dict = {
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
    "7": [(0, -1), (1, 0)],
    "F": [(0, 1), (1, 0)],
    "S": [(0, 1), (0, -1), (1, 0), (-1, 0)],
}

filename = input("What file to process?")

with open(filename) as file:
    pipe_map = np.matrix([list(line.strip()) for line in file.readlines()])

#remember that matrix is (y,x)   
start_loc = list(zip(*np.where(pipe_map == "S")))[0]

pipe_map[start_loc] = find_start_pipe(start_loc, pipe_map)

path = []
path = traverse_pipe(start_loc, pipe_map, path)

print("Steps till farthest from start =", len(path)//2)