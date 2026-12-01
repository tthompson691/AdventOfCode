from utils.utils import read_input

def get_id_counts(ids):
    id_counts = {i: 0 for i in set(ids)}
    for i in ids:
        id_counts[i] += 1
        
    return sorted(list(id_counts.items()), key=lambda x: x[1])

def part1(id_counts):
    maxes = [x[0] for x in id_counts[-3:]]
    return maxes[0] * maxes[1] * maxes[2]


def part2(id_counts):
    mins = [x[0] for x in id_counts[:3]]
    return mins[0] * mins[1] * mins[2]

if __name__ == "__main__":
    ids = [int(x) for x in read_input(2026, 1, source="real")]
    id_counts = get_id_counts(ids)
    print(f"PART 1: {part1(id_counts)}")
    print(f"PART 2: {part2(id_counts)}")
