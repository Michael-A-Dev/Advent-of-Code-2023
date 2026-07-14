#Advent of Code Day 5 - Part 1

def findpair(inp, mapping):
    for x in mapping:
        if inp >= x[1] and inp <= (x[1] + x[2]):
            #in range of a thing
            #return mapped destination
            offset = inp - x[1]
            return x[0] + offset
        
    #If not in any range, then it's same as input
    return inp
        

filename = input("What file to process?")

with open(filename) as file:
    #Flag to denote current map input
    flag = ""
    
    seeds = []
    seedtosoil = []
    soiltofert = []
    ferttowater = []
    watertolight = []
    lighttotemp = []
    temptohumid = []
    humidtoloc = []

    for line in file:
        if not line.strip():
            continue
        
        if "seeds" in line:
            temp = line.split(":")
            temp = temp[1].strip()
            for x in temp.split():
                seeds.append(int(x))
            continue
        
        if "seed-to-soil" in line:
            flag = "seedtosoil"
            continue
        
        if "soil-to-fertilizer" in line:
            flag = "soiltofert"
            continue
        
        if "fertilizer-to-water" in line:
            flag = "ferttowater"
            continue
        
        if "water-to-light" in line:
            flag = "watertolight"
            continue
        
        if "light-to-temperature" in line:
            flag = "lighttotemp"
            continue
        
        if "temperature-to-humidity" in line:
            flag = "temptohumid"
            continue
        
        if "humidity-to-location" in line:
            flag = "humidtoloc"
            continue
        
        match flag:
            case "seedtosoil":
                seedtosoil.append([int(d) for d in line.split()])
                continue
            case "soiltofert":
                soiltofert.append([int(d) for d in line.split()])
                continue
            case "ferttowater":
                ferttowater.append([int(d) for d in line.split()])
                continue
            case "watertolight":
                watertolight.append([int(d) for d in line.split()])
                continue
            case "lighttotemp":
                lighttotemp.append([int(d) for d in line.split()])
                continue
            case "temptohumid":
                temptohumid.append([int(d) for d in line.split()])
                continue
            case "humidtoloc":
                humidtoloc.append([int(d) for d in line.split()])
                continue
            case _:
                print("Flags broke somehow")
                exit(1)

    lowest_loc = 0
    
    for seed in seeds:
        soil = findpair(seed, seedtosoil)
        fert = findpair(soil, soiltofert)
        water = findpair(fert, ferttowater)
        light = findpair(water, watertolight)
        temp = findpair(light, lighttotemp)
        humid = findpair(temp, temptohumid)
        loc = findpair(humid, humidtoloc)

        print("Location for Seed", seed, "=", loc)        

        if lowest_loc == 0:
            lowest_loc = loc
        elif loc < lowest_loc:
            lowest_loc = loc
            
    print("Lowest Location =", lowest_loc)