counts = {}
with open(r"C:\repos\mpn1891\aoc2026\input\D1_test.txt") as f:
    for line in f:
        item_id = int(line)
        print(item_id)
        counts[item_id] = counts.get(item_id, 0) + 1

sorted_data = sorted(counts, key=counts.get, reverse=True)
top3 = sorted_data[:3]
bottom3 = sorted_data[-3:]
print(top3[0] * top3[1] * top3[2])
print(bottom3[0] * bottom3[1] * bottom3[2])