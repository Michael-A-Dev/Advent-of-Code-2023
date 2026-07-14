#Advent of Code Day 2 - Part 2

def getmincolours(sets):
    min_red = 0
    min_green = 0
    min_blue = 0
    
    for s in sets:
        s = s.strip()
        num = int(s.split(" ")[0])
        colour = s.split(" ")[1]
        if colour == "red":
            if num > min_red:
                min_red = num
        elif colour == "green":
            if num > min_green:
                min_green = num
        elif colour == "blue":
            if num > min_blue:
                min_blue = num
        
    return (min_red, min_green, min_blue)

filename = input("What file to process?")

total_power = 0;

with open(filename) as file:
    for line in file:

        split = line.split(":")
        game = split[0]
        data = split[1]
        
        id = int(game.split(" ")[1])
        
        data = data.replace(";", ",")
        sets = data.split(",")
        minimums = getmincolours(sets)

        power = 1;
        for m in minimums:
            power = power * m
        
        total_power += power
        print(line.rstrip())
        print(minimums)
        print("Power =", power, "\n")

print("Total of all Powers =", total_power)