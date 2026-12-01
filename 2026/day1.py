import math
from collections import Counter

ids = input("P: ").split()

ids_with_count = Counter(ids).most_common()
print(ids_with_count)
ids_with_count.reverse()
print(math.prod([int(x[0]) for x in ids_with_count[:3]]))
