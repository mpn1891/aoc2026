array = []

def check_r(row,col,adj):
    if array[row][col+adj] == "#":
        return True
    else:
        return False

def check_d(row,col,adj):
    print(row,col,adj)
    if array[row+adj][col] == "#":
        return True
    else:
        return False

def check_dr(row,col,adj):
    if array[row+adj][col+adj] == "#":
        return True
    else:
        return False


with open(r"C:\Users\mpmartin\repos\aoc2026\input\D3_test.txt","r") as f:
        for val in f.read().splitlines():
            array.append(val)
            
            
print(array)

cur_row = 0
cur_col = 0

total_rows = len(array)
total_cols = len(array[0])
squares = 0
for row in range(0, total_rows):
    for col in range(0,total_cols):
        if array[row][col] == ".":
            continue
        else:
            
        for i in range(col+1,total_cols):

        print(row, col)
                          

print(total_rows)
print(total_cols)
print("part1: " + str (squares))


     




   
        

            
            

            


            