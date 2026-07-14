#Advent of Code Day 6 - Part 1

filename = input("What file to process?")

with open(filename) as file:
    inp = file.readlines()
    
times = inp[0].split(":")
dists = inp[1].split(":")

time = times[1].strip().split()
dist = dists[1].strip().split()

error_margin = 1

i = 0
while i < len(time):
    t = int(time[i])
    d = int(dist[i])
    wins = 0

    x = 1
    while x < t:
        temp_t = t - x
        temp_d = x * temp_t
        
        if temp_d > d:
            wins += 1
        x += 1
        
    error_margin = error_margin * wins
    i += 1

print("Error Margin =", error_margin)