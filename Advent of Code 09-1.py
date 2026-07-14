#Advent of Code Day 9 - Part 1

def extrapolate(history):
    diff_list = []

    i = 1
    while i < len(history):
        diff = history[i] - history[i-1]
        diff_list.append(diff)
        i += 1
    
    if diff_list.count(diff_list[0]) == len(diff_list):
        return diff_list[0]
    
    e = extrapolate(diff_list) + diff_list[-1]
    return e

filename = input("What file to process?")

histories = []
with open(filename) as file:
    for line in file:
        s = line.split()
        temp = [int(x) for x in s]
        histories.append(temp)

total_extrapolation = 0

for h in histories:
    e = extrapolate(h)
    extrap = h[-1] + e
    total_extrapolation += extrap
    
print("Total extrapolation of histories =", total_extrapolation)