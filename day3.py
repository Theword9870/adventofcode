import numpy as np

with open("challange2.txt","r") as file:
    tree_map = [x.strip() for x in file.readlines()]
tree_map = np.array([list(x) for x in tree_map])
trees = np.argwhere(tree_map == "#")
found_trees = trees.copy()

# print(tree_map)
# print(trees)
# print(trees[trees[:, 0]==0])

# for x in range(0, tree_map.shape[0]):
#     print(trees[trees[:, 0]==x])
for tree in trees:
    trees_in_rows = trees[(trees[:, 0] == tree[0]) & (trees[:,1] != tree[1])]
    trees_in_cols = trees[(trees[:, 1] == tree[1]) & (trees[:,0] != tree[0])]
    print(trees_in_rows[])
    for pos_tree in trees_in_rows:
        pass



