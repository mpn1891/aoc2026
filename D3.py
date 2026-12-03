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
i = 0
j = 0
for row in array:
    j= 0
    for val in row:
        print("row" + str(row) + "pos" + str(val) + str(i) + str(j))
        if val == ".":
            continue
        else:
            for adjust in range(j,total_cols-j):
                print("adjust" + str(adjust))
                if check_r(i,j,adjust):
                    #print ("right check pass")
                    if i + adjust > total_rows-1:
                        continue
                    elif check_d(i,j,adjust):
                        #print ("down check pass")
                        if check_dr(i,j,adjust):
                           # print("down right check pass")
                            print ("SQUARE" + str(i) + str(j) + str(adjust))
                            squares += 1
        
        j += 1
    i += 1
                          

print(total_rows)
print(total_cols)
print("part1: " + str (squares))


     




   
        

            
            

            


            