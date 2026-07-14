#Dynamic Spacing.
triangle = [[1],]
i = 0

while i < 15:
    line = triangle[i]
    j = 0
    new_line = [1]
    while j < len(line) - 1:
        new_num = line[j] + line[j+1]
        new_line.append(new_num)
        j += 1
    new_line.append(1)
    triangle.append(new_line)
    i += 1

spacing = len(str(max(triangle[-1])))
if spacing % 2 == 0:
    spacing += 1
space = ""

i = 0
while i < spacing:
    space = space + " "
    i += 1

lines = []
for t in triangle:
    line = ""
    first = True
    for l in t:
        if first:
            line = str(l)
            first = False
        else:
            line = line + space + str(l)
    lines.append(line)
    
pad = len(lines[-1])
if pad % 2 == 0:
    pad += 1
for l in lines:
    print(l.center(pad))
    
#Basic ass triangle
# triangle = ["1"]
# i = 0

# while i < 30:
#     line = triangle[i].split()
#     j = 0
#     new_line = "1"
#     while j < len(line) - 1:
#         new_num = int(line[j]) + int(line[j+1])
#         new_line = new_line + " " + str(new_num)
#         j += 1
#     new_line = new_line + " 1"
#     triangle.append(new_line)
#     i += 1

# pad = len(triangle[-1])

# for t in triangle:
#     print(t.center(pad))

#Amandas Original
# Triangle = [1, [1,1]]
# Counter = 0
# while Counter < 15:
#     CurrentRow = Triangle[-1]
#     NewRow = [1]
#     for i in range(len(CurrentRow) -1):
#         NewEle = CurrentRow[i] + CurrentRow[i+1]
#         NewRow.append(NewEle)
        
#     NewRow.append(1)
#     Triangle.append(NewRow)
#     Counter += 1 

# MaxLength = len(str(max(Triangle[-1])))
# FormattedRow = []
# for row in Triangle:
#         FormattedRow.append([f"{str(num):<{MaxLength}}" for num in row])

# for formatted_row in FormattedRow:
#     print(FormattedRow)