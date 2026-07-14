#Advent of Code Day 1 - Part 2

def getnumfromword(word):

    match word:
        case "zero":
            return '0'
        case "one":
            return '1'
        case "two":
            return '2'
        case "three":
            return '3'
        case "four":
            return '4'
        case "five":
            return '5'
        case "six":
            return '6'
        case "seven":
            return '7'
        case "eight":
            return '8'
        case "nine":
            return '9'
        case _:
            return '0'

filename = input("What file to process?")

total = 0;

words = {"zero","one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}

with open(filename) as file:
    for line in file:
        print(line.rstrip())

        found_first = False

        first_num = '0'
        fnum_index = 999
        last_num = '0'
        lnum_index = 0

        first_word = ""
        fword_index = 999
        last_word = ""
        lword_index = 0
        
        for word in words:

            result = line.find(word)
            eresult = line.rfind(word)

            if result > -1:
                if result < fword_index:
                    fword_index = result
                    first_word = word
            if eresult > -1:
                if eresult > lword_index:
                    lword_index = eresult
                    last_word = word

        #print("First word = ", first_word, " at ", fword_index, "\n")
        #print("Last word = ", last_word, " at ", lword_index, "\n")

        i = 0
        for char in line:
            try:
                num = int(char)
                if not found_first:
                    first_num = char
                    fnum_index = i
                    found_first = True
                last_num = char
                lnum_index = i
                #print("First num = ", first_num, " & Last num = ", last_num)
            except:
                #print("Skipping ", char)
                pass

            i += 1

        first = '0'
        last = '0'
        if fword_index < fnum_index:
            first = getnumfromword(first_word)
        else:
            first = first_num

        if lword_index > lnum_index:
            last = getnumfromword(last_word)
        else:
            last = last_num

        line_total = first + last
        print("Line Total = ", line_total, "\n")
        total += int(line_total)
print("Complete Total = ", total)