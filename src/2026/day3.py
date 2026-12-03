import numpy as np

from utils.utils import read_input

def p1_determine_if_square(tree_loc, size):
    test_locs = [
        (tree_loc[0] + size, tree_loc[1]),
        (tree_loc[0], tree_loc[1] + size),
        (tree_loc[0] + size, tree_loc[1] + size)
    ]

    if all(test_loc in tree_locs for test_loc in test_locs):
        return True
    else:
        return False

def determine_all_squares_one_tree_one_size(tree_loc, size):
    p1_trees = p2_trees = 0
    # get all taxicab permutations for a square size
    taxicab_deltas = [(i, size - i) for i in range(1, size + 1)]
    if size == 6:
        taxicab_deltas
    for delta in taxicab_deltas:
        cur_tree_loc = tree_loc
        # first check down and right from starter tree
        if (cur_tree_loc[0] + delta[0], cur_tree_loc[1] + delta[1]) in tree_locs:
            cur_tree_loc = (tree_loc[0] + delta[0], tree_loc[1] + delta[1])
        else:
            continue
        
        # then down and left from previous tree
        if (cur_tree_loc[0] + delta[1], cur_tree_loc[1] - delta[0]) in tree_locs:
            cur_tree_loc = (cur_tree_loc[0] + delta[1], cur_tree_loc[1] - delta[0])
        else:
            continue
        
        # then up and left from THAT tree
        if (cur_tree_loc[0] - delta[0], cur_tree_loc[1] - delta[1]) in tree_locs:
            cur_tree_loc = (cur_tree_loc[0] + delta[1], cur_tree_loc[1] - delta[0])
            p2_trees += 1

            if 0 in delta:
                p1_trees += 1
        else:
            continue

    return p1_trees, p2_trees


def find_all_squares_of_size(size):
    p1_squares = p2_squares = 0
    for tree_loc in tree_locs:
        p1_tree_squares, p2_tree_squares, all_squares_found = determine_all_squares_one_tree_one_size(tree_loc, size)
        p1_squares += p1_tree_squares
        p2_squares += p2_tree_squares
    
    return p1_squares, p2_squares

if __name__ == "__main__":
    # not proud of this runtime but DMGA
    forest = np.array([list(d) for d in read_input(2026, 3, source="real")])
    tree_locs = [tuple(x) for x in np.argwhere(forest=="#")]
    p1_total_squares = p2_total_squares = 0
    for side_len in range(1, forest.shape[0] + 1):
        p1_squares, p2_squares = find_all_squares_of_size(side_len)
        p1_total_squares += p1_squares
        p2_total_squares += p2_squares

    print(f"PART 1: {p1_total_squares}")
    print(f"PART 2: {p2_total_squares}")