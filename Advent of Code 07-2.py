#Advent of Code Day 7 - Part 2

from enum import Enum

class HandType(Enum):
    FiveOfAKind = 7
    FourOfAKind = 6
    FullHouse = 5
    ThreeOfAKind = 4
    TwoPair = 3
    OnePair = 2
    HighCard = 1

card_values = {
    "J": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "T": 10,
    "Q": 12,
    "K": 13,
    "A": 14
}

def find_type(hand):
    lockout = ["J"]
    card_count = []
    jokers = hand.count("J")
    
    if jokers == 5:
        return HandType.FiveOfAKind
        
    for c in hand:
        if c in lockout:
            continue
        
        num = hand.count(c)
        if num == 5 or num + jokers == 5:
            return HandType.FiveOfAKind
        if num == 4 or num + jokers == 4:
            return HandType.FourOfAKind
        
        lockout.append(c)
        card_count.append(num)

    index = card_count.index(max(card_count))
    card_count[index] = card_count[index] + jokers
    if 3 in card_count:
        if 2 in card_count:
            return HandType.FullHouse
        else:
            return HandType.ThreeOfAKind
    
    if card_count.count(2) == 2:
        return HandType.TwoPair
    
    if 2 in card_count:
        return HandType.OnePair

    return HandType.HighCard

def merge_sort(sort):
    temp_sorted = []
    if len(sort) > 1:
        middle = len(sort) // 2
        
        left = sort[:middle]
        right = sort[middle:]
        
        left = merge_sort(left)
        right = merge_sort(right)
        
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i][2].value < right[j][2].value:
                temp_sorted.append(left[i])
                i += 1
            elif right[j][2].value < left[i][2].value:
                temp_sorted.append(right[j])
                j += 1
            else:
                left_hand = left[i][0]
                right_hand = right[j][0]
                
                k = 0
                while k < 5:
                    l = card_values[left_hand[k]]
                    r = card_values[right_hand[k]]
                    if l < r:
                        temp_sorted.append(left[i])
                        i += 1
                        break
                    if r < l:
                        temp_sorted.append(right[j])
                        j += 1
                        break
                    k += 1
        
        while i < len(left):
            temp_sorted.append(left[i])
            i += 1
        
        while j < len(right):
            temp_sorted.append(right[j])
            j += 1
    else:
        temp_sorted.append(sort[0])
    
    return temp_sorted
                        
filename = input("What file to process?")

with open(filename) as file:
    temp = file.readlines()
    
hands = []
for t in temp:
    h = t.split()[0]
    b = t.split()[1]
    handtype = find_type(h)
    hands.append((h, b, handtype))
    
sorted_hands = merge_sort(hands)

total_winnings = 0
i = 1
for hand in sorted_hands:
    total_winnings += (int(hand[1]) * i)
    i += 1
    
print("Total Winnings =", total_winnings)