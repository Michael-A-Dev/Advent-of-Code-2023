#Advent of Code Day 4 - Part 1

filename = input("What file to process?")
total_value = 0
with open(filename) as file:
    for line in file:
        split = line.split(":")
        card = split[0]
        data = split[1]
        
        win = data.split("|")[0]
        personal = data.split("|")[1]
        
        win = win.strip().split(" ")
        personal = personal.strip().split(" ")

        wins = [w for w in win if w]
        personals = [p for p in personal if p]

        win_nums = []
        personal_nums = []
        for w in wins:
            win_nums.append(int(w.strip()))
        
        for p in personals:
            personal_nums.append(int(p.strip()))
        
        print("win =", win_nums)
        print("personal =", personal_nums)
        
        value = 0
        first_match = True
        for w in win_nums:
            if w in personal_nums:
                if first_match:
                    value = 1
                    first_match = False
                else:
                    value = value * 2
        print(value)
        total_value += value
        
    print(total_value)