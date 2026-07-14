#Advent of Code Day 3 - Part 1
import numpy
numpy.set_printoptions(threshold=numpy.inf)

def getbeforenums(matrix, x, lockout):
    before = ''
    if x[1]-1 < 0:
        return matrix[x]
    if matrix[x[0], x[1]-1].isnumeric():
        before = getbeforenums(matrix, (x[0], x[1]-1), lockout)
    else:
        lockout.append(x)
        return matrix[x]
    newbefore = before + matrix[x]
    lockout.append(x)
    return newbefore

def getafternums(matrix, x, lockout):
    after = ''
    if x[1]+1 == matrix.shape[1]:
        return matrix[x]
    if matrix[x[0], x[1]+1].isnumeric():
        after = getafternums(matrix, (x[0], x[1]+1), lockout)
    else:
        lockout.append(x)
        return matrix[x]
    newafter = matrix[x] + after
    lockout.append(x)
    return newafter
        

filename = input("What file to process?")
symbols = ["!","@","#","$","%","^","&","*","(",")","_","+","-","=","{","}","|","[","]","\\",":","\"",";","'","<",">","?",",","/"]
with open(filename) as file:
    matrix = numpy.matrix([list(line.strip()) for line in file.readlines()])
    foundsymbols = numpy.isin(matrix, symbols)
    symbol_coords = list(zip(*numpy.where(foundsymbols == True)))
    number_coords = []
    for x in symbol_coords:
    #x = symbol_coords[0]
    
        if matrix[x[0]-1, x[1]-1].isnumeric():
            number_coords.append(tuple((x[0]-1, x[1]-1)))
        if matrix[x[0]-1, x[1]].isnumeric():
            number_coords.append(tuple((x[0]-1, x[1])))
        if matrix[x[0]-1, x[1]+1].isnumeric():
            number_coords.append(tuple((x[0]-1, x[1]+1)))
        
        if matrix[x[0], x[1]-1].isnumeric():
            number_coords.append(tuple((x[0], x[1]-1)))
        if matrix[x[0], x[1]+1].isnumeric():
            number_coords.append(tuple((x[0], x[1]+1)))
        
        if matrix[x[0]+1, x[1]-1].isnumeric():
            number_coords.append(tuple((x[0]+1, x[1]-1)))
        if matrix[x[0]+1, x[1]].isnumeric():
            number_coords.append(tuple((x[0]+1, x[1])))
        if matrix[x[0]+1, x[1]+1].isnumeric():
            number_coords.append(tuple((x[0]+1, x[1]+1)))
    
    number_coords = list(dict.fromkeys(number_coords))
    lockout = []
    print(number_coords)
    final_total = 0
    for x in number_coords:
        prefix = ''
        suffix = ''
        if x in lockout:
            continue
        prefix = getbeforenums(matrix, x, lockout)
        suffix = getafternums(matrix, x, lockout)
        if not prefix == '' and not suffix == '':
            num = prefix[:-1] + suffix
        else:
            num = prefix + suffix
        print("Final =", num)
        final_total += int(num)
print(final_total)