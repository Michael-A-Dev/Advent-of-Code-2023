#Advent of Code Day 2 - Part 1

def checkifvalid(sets):
    total_red = 12
    total_green = 13
    total_blue = 14
    
    for s in sets:
        s = s.strip()
        num = int(s.split(" ")[0])
        colour = s.split(" ")[1]
        if colour == "red":
            if num > total_red:
                return False
        elif colour == "green":
            if num > total_green:
                return False
        elif colour == "blue":
            if num > total_blue:
                return False
    return True

filename = input("What file to process?")

total_ids = 0;

with open(filename) as file:
    for line in file:
        possible = True

        split = line.split(":")
        game = split[0]
        data = split[1]
        
        id = int(game.split(" ")[1])
        
        sets = data.split(";")
        
        for s in sets:
            subsets = s.split(",")
            possible = checkifvalid(subsets)
            if not possible:
                break

        print(line.rstrip())
        print("Possible =", possible, "\n")

        if possible:
            total_ids += id
            
print("Total of Valid IDs =", total_ids)