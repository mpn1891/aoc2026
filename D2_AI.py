path = "roygbv"
index = {color: i for i, color in enumerate(path)}
counts = [0] * 6

with open(r"C:\repos\mpn1891\aoc2026\input\D2.txt") as f:
    program = f.read().strip()

pos = 0
part1 = 0
for color in program:
    nxt = index[color]
    part1 += (nxt - pos) % 6 or 6
    pos = nxt
    counts[nxt] += 1
print(part1)

# Furthest move is always the current color (a full lap), then the color
# behind it. Once a color is chosen, every extra copy of it is another lap of 6.
pos = 0
part2 = 0
for nxt in (0, 5, 4, 3, 2, 1):
    count = counts[nxt]
    if count:
        part2 += ((nxt - pos) % 6 or 6) + 6 * (count - 1)
        pos = nxt
print(part2)
