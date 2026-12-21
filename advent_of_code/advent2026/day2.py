""" Day 2: Fulminating Farmland """

with open("day2_input.txt", encoding="utf-8") as f:
    puzzle_input = f.read()

day1_test_input_1 = "roygbv"  # 11
day1_test_input_2 = "vbgyor"  # 30
day1_test_input_3 = "vvvvvv"  # 35
day2_test_input_1 = "rybryb"  # 32 (rrbbyy)
day2_test_input_2 = "vrvbvg"  # 33 (rvvvbg)
day2_test_input_3 = "groovyyoyo"  # 55
day2_test_input_4 = "roygbvroygbvroygbv"  # 103

INPUT = puzzle_input
WAYPOINTS = "roygbv"
PATH = WAYPOINTS*1000

# Part 1


def determine_distance_traveled(program: str, path: str) -> int:
    total_distance = 0
    for char in program:
        current_position = path.find(char)
        if current_position == 0:
            current_position = path.find(char, current_position + 1)
        # print(f"Current pos: {current_position}")
        total_distance += current_position
        # print(f"Total distance: {total_distance}")
        path = path[current_position:]
        # print(f"Path: {path}")

    return total_distance


print(determine_distance_traveled(INPUT, PATH))  # 3362

# Part 2

count_r = INPUT.count("r")
count_o = INPUT.count("o")
count_y = INPUT.count("y")
count_g = INPUT.count("g")
count_b = INPUT.count("b")
count_v = INPUT.count("v")

new_program = f"{"r" * count_r}{"v" * count_v}{"b" * count_b}{"g" * count_g}{"y" * count_y}{"o" * count_o}"

print(new_program)
print(determine_distance_traveled(new_program, PATH))  # 5509
