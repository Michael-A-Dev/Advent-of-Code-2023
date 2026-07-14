#Advent of Code Day 1 - Part 1

filename = input("What file to process?")

total = 0;
with open(filename) as file:
    for line in file:
        print(line.rstrip())
        
        found_first = False
        first_num = '0'
        last_num = '0'

        for char in line:
            try:
                num = int(char)
                if not found_first:
                    first_num = char
                    found_first = True
                last_num = char
                #print("First num = ", first_num, " & Last num = ", last_num)
            except:
                #print("Skipping ", char)
                continue

        line_total = first_num + last_num
        print("Line Total = ", line_total, "\n")
        total += int(line_total)

print("Complete Total = ", total)