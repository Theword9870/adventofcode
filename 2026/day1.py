import math
from collections import Counter

ids = input("P: ").split()

ids_with_count = Counter(ids).most_common()
print(ids_with_count)
print(f"Part 1: {math.prod([int(x[0]) for x in ids_with_count[:3]])}")
ids_with_count.reverse()
print(f"Part 2: {math.prod([int(x[0]) for x in ids_with_count[:3]])}")
