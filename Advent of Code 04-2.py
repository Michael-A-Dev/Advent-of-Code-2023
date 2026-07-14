#Advent of Code Day 4 - Part 2

def solvecard(card_num, card_collection):
    card = [card for card in card_collection if card[0] == str(card_num)]
    win_nums = card[0][1]
    personal_nums = card[0][2]
    
    value = 0
    for w in win_nums:
        if w in personal_nums:
            value += 1
    extras = value
    i = 1
    while i <= extras:
        value += solvecard(card_num + i, card_collection)
        i += 1
    
    #print("card =", card_num, "value =", value)
    return value
    

filename = input("What file to process?")
total_value = 0
card_collection = []
with open(filename) as file:
    for line in file:
        split = line.split(":")
        card = split[0]
        data = split[1]
        
        card_num = card.split()[1]
        win = data.split("|")[0]
        personal = data.split("|")[1]
        
        win = win.strip().split()
        personal = personal.strip().split()

        win_nums = []
        personal_nums = []
        for w in win:
            win_nums.append(int(w.strip()))
        
        for p in personal:
            personal_nums.append(int(p.strip()))
        
        card_collection.append((card_num, win_nums, personal_nums)) 

    print(card_collection)
    total_value = len(card_collection)
    for card in card_collection:
        total_value += solvecard(int(card[0]), card_collection)
        print("card =", card[0], "total val =", total_value)
    print(total_value)