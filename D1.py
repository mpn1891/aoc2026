array = []
with open(r"C:\repos\mpn1891\aoc2026\Input\D1.txt","r") as f:
        for val in f.read().split():
            array.append(val)
            
            
matrix = []
for x in array:
    is_first_in_any_row = any(row and row[0] == x for row in matrix)
    if is_first_in_any_row:
        continue
    else:
        matrix.append((x,array.count(x)))
        
sorted_data = sorted(matrix, key=lambda y: y[1],reverse = True)

print (int(sorted_data[0][0]) * int(sorted_data[1][0]) * int(sorted_data[2][0]))

print (int(sorted_data[-1][0]) * int(sorted_data[-2][0]) * int(sorted_data[-3][0]))


            