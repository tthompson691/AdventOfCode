from utils.utils import read_input
from collections import Counter

def calc_distance(program):
    distance = 0
    cur_pos = "r"
    for next_pos in program:
        diff = positions[next_pos] - positions[cur_pos]
        if diff > 0:
            distance += diff
        elif diff <= 0:
            distance += 6 + diff
        cur_pos = next_pos
    
    return distance

if __name__ == "__main__":
    program = read_input(2026, 2, source="real")[0]
    positions = {j: i for i, j in enumerate("roygbv")}
    print(f"PART 1: {calc_distance(program)}")
    pos_counts = Counter(program)
    optimal_order = "rvbgyo"
    optimal_program = ""
    for o in optimal_order:
        if o in optimal_order:
            optimal_program += o * pos_counts[o]

    print(f"PART 2: {calc_distance(optimal_program)}")

