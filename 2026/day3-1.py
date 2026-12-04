import numpy as np

with open("challange.txt", "r") as file:
    tree_map = [x.strip() for x in file.readlines()]

tree_map = np.array([list(x) for x in tree_map])
trees = np.argwhere(tree_map == "#")

# Convert coordinates to a set of tuples for exact and fast O(1) lookups
tree_set = set(map(tuple, trees))

count = 0
for tree in trees:
    trees_in_rows = trees[(trees[:, 0] == tree[0]) & (trees[:, 1] != tree[1])]
    
    dist = [int(pos_tree[1] - tree[1]) for pos_tree in trees_in_rows]
    dist = [x for x in dist if x > 0]

    for d in dist:
        valid_tree_col = (tree[0] + d, tree[1])
        valid_tree_row = (tree[0], tree[1] + d)
        valid_tree_both = (tree[0] + d, tree[1] + d)

        # Check all three corners directly against the set
        if (valid_tree_col in tree_set and
            valid_tree_row in tree_set and
            valid_tree_both in tree_set):
            print("-")
            print(tuple(tree))
            print(valid_tree_col)
            print(valid_tree_row)
            print(valid_tree_both)
            count += 1

print(count)
