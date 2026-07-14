#Advent of Code Day 5 - Part 2

def findpair(inp, mapping):
    for x in mapping:
        if inp >= x[1] and inp <= (x[1] + x[2]):
            #in range of a thing
            #return mapped destination
            offset = inp - x[1]
            return x[0] + offset
        
    #If not in any range, then it's same as input
    return inp

def findrange(in_range, mapping):
    output = []
    offset = in_range[1] - in_range[0]

    if offset == 0:
        num = findpair(in_range[0], mapping)
        output.append((num,num))
        return output

    for m in mapping:
        if (m[1] <= in_range[0] <= (m[1] + m[2])): #If our start number is within the map range
            if (m[1] <= in_range[1] <= (m[1] + m[2])): #if out end number is also within range, we can just map the range
                out0 = findpair(in_range[0], mapping)
                out1 = findpair(in_range[1], mapping)
                output.append((out0, out1))
                return output
            else: #if the end isn't in range, we can't just map the range so we split it.
                midway = int(offset / 2)
                first_half = (in_range[0], in_range[0] + midway)
                second_half = (in_range[0] + midway + 1, in_range[1])
                output.extend(findrange(first_half, mapping))
                output.extend(findrange(second_half, mapping))
                return output
        if (m[1] <= in_range[1] <= (m[1] + m[2])): #if only end number in range, also need to split it.
            midway = int(offset / 2)
            first_half = (in_range[0], in_range[0] + midway)
            second_half = (in_range[0] + midway + 1, in_range[1])
            output.extend(findrange(first_half, mapping))
            output.extend(findrange(second_half, mapping))
            return output
            
    output.append(in_range)
    return output

def consolidateranges(clist):
    sorted_list = sorted(clist, key=lambda x: x[0])
    condensed = []
    start_r = 0        
    end_r = 0
    for s in sorted_list:
        if s == sorted_list[0]:
            start_r = s[0]
            end_r = s[1]
            continue
        
        if s[0] != end_r + 1:
            condensed.append((start_r, end_r))
            start_r = s[0]
            end_r = s[1]
            continue
        
        if s[0] == end_r + 1:
            end_r = s[1]
            continue
        
    condensed.append((start_r, end_r))
    return condensed
            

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
            temp = temp.split()
            i = 0
            while i < len(temp):
                seeds.append((int(temp[i]), (int(temp[i]) + int(temp[i+1]))))
                i += 2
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
        soil_range = consolidateranges(findrange(seed, seedtosoil))
        fert_range = []
        water_range = []
        light_range = []
        temp_range = []
        humid_range = []
        loc_range = []
        for soil in soil_range:
            fert_range.extend(consolidateranges(findrange(soil, soiltofert)))
        for fert in fert_range:
            water_range.extend(consolidateranges(findrange(fert, ferttowater)))
        for water in water_range:
            light_range.extend(consolidateranges(findrange(water, watertolight)))
        for light in light_range:
            temp_range.extend(consolidateranges(findrange(light, lighttotemp)))
        for temp in temp_range:
            humid_range.extend(consolidateranges(findrange(temp, temptohumid)))
        for humid in humid_range:
            loc_range.extend(consolidateranges(findrange(humid, humidtoloc)))
        
        this_loc = 0
        
        for loc in loc_range:
            if loc == loc_range[0]:
                this_loc = loc[0]
                continue
            if loc[0] < this_loc:
                this_loc = loc[0]
       
        if seed == seeds[0]:
            lowest_loc = this_loc
        elif this_loc < lowest_loc:
            lowest_loc = this_loc
        print("Current lowest location =", lowest_loc)
    print("Final Lowest Location =", lowest_loc)