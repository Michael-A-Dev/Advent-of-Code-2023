#Advent of Code Day 3 - Part 2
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
final_total = 0
with open(filename) as file:
    matrix = numpy.matrix([list(line.strip()) for line in file.readlines()])
    gear_coords = list(zip(*numpy.where(matrix == '*')))
    for x in gear_coords:
        number_coords = []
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
        
        lockout = []
        nums = []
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
            nums.append(int(num))
        
        if not len(nums) == 2:
            continue
        
        ratio = nums[0] * nums[1]
        final_total += ratio
        
print(final_total)