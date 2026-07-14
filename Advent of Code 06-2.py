#Advent of Code Day 6 - Part 2

filename = input("What file to process?")

with open(filename) as file:
    inp = file.readlines()
    
times = inp[0].split(":")
dists = inp[1].split(":")

time = times[1].strip().split()
dist = dists[1].strip().split()

t = ''
d = ''

for x in time:
    t = t + x
    
for x in dist:
    d = d + x

t = int(t)
d = int(d)

total_wins = 0

x = 1
while x < t:
    print(x, "out of", t)
    temp_t = t - x
    temp_d = x * temp_t
        
    if temp_d > d:
        total_wins += 1
    x += 1
        
print("Total Wins =", total_wins)