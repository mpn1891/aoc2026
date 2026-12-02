input = []

counted_input_dict = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0
}

path = ['r','o','y','g', 'b', 'v']
with open(r"C:\repos\mpn1891\aoc2026\Input\D2.txt","r") as f:
        for val in f.read():
            input.append(val)
            counted_input_dict[val] = counted_input_dict.get(val,0) + 1
            
cur_pos = 0
dist_traveled = 0

for x in input:

    if x in path[cur_pos+1:len(path)]:
        pos = path.index(x)
        dist_traveled += pos - cur_pos
        
        cur_pos = pos
    else:
        dist_traveled += len(path) - cur_pos
        cur_pos = 0      
        pos = path.index(x)
        dist_traveled += pos - cur_pos
        cur_pos = pos
        
print("part 1:" + str(dist_traveled))


counted_input_list = [counted_input_dict['r'],counted_input_dict['o'],counted_input_dict['y'],counted_input_dict['g'],counted_input_dict['b'],counted_input_dict['v']]

cur_pos = 0
visited = 0
check_pos = 0
dist_traveled = 0
for y in range(0,len(input)):
    travel = 6
    while 1==1:
        if counted_input_list[check_pos] != 0:
            dist_traveled += travel
            
            counted_input_list[check_pos] -= 1
            break
        else:
            travel -= 1
            check_pos -= 1
            if check_pos < 0:
                check_pos = 5
            

print("part 2:" + str(dist_traveled))
   
        

            
            

            


            