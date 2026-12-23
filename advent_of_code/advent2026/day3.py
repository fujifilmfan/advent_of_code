"""Day 3: Foggy Forest"""

from itertools import combinations

with open("day3_input.txt", encoding="utf-8") as f:
    puzzle_input = f.read().splitlines()

day3a_test_input1 = ["#...#", ".....", ".....", ".....", "#...#"]  # 1
day3a_test_input2 = [".#..#", ".....", ".....", ".#..#", "....."]  # 1
day3a_test_input3 = [".....", ".....", ".##..", ".##..", "....."]  # 1
day3a_test_input4 = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]  # 1
day3a_test_input5 = ["#..#", ".##.", ".##.", "#..#"]  # 2
day3a_test_input6 = ["#...#", ".....", "..#.#", ".....", "#.#.#"]  # 2
day3a_test_input7 = [
    "#...#..",
    ".......",
    "..#...#",
    ".......",
    "#...#..",
    ".......",
    "..#...#",
]  # 2
day3a_test_input8 = [".##..", ".##.#", ".....", "#.##.", "..##."]  # 2
day3a_test_input9 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]  # 5
day3a_test_input10 = ["#####", "#####", "#####", "#####", "#####"]  # 30
day3b_test_input1 = [".#...", "....#", ".....", "#....", "...#."]  # 1
day3b_test_input2 = ["..#..", ".....", "#...#", ".....", "..#.."]  # 1
day3b_test_input3 = [
    "....#..",
    ".......",
    "#......",
    ".......",
    "......#",
    ".......",
    "..#....",
]  # 1
day3b_test_input4 = [
    "#..#..#",
    ".......",
    ".......",
    "#..#..#",
    ".......",
    ".......",
    "#..#..#",
]  # 6
day3b_test_input5 = [
    "..#....",
    "....#..",
    ".#....#",
    "...#...",
    "#....#.",
    "..#....",
    "....#..",
]  # 6
day3b_test_input6 = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]  # 5
day3b_test_input7 = [
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
]  # 196

INPUT = puzzle_input


# Part 1


def check_position(puzzle: list, row: int, column: int) -> bool:
    try:
        if puzzle[row][column] == "#":
            return True
    except IndexError:
        return False
    return False


square_count = 0
for i, row in enumerate(INPUT):
    possible_corners = [i for i, char in enumerate(row) if char == "#"]
    # print(possible_corners)
    for first, second in combinations(possible_corners, 2):
        spacing = second - first
        # print(spacing)
        bottom_left = check_position(INPUT, i + spacing, first)
        # print(bottom_left)
        bottom_right = check_position(INPUT, i + spacing, second)
        # print(bottom_right)
        if bottom_left and bottom_right:
            square_count += 1
print(square_count)  # 357

# Part 2

square_count = 0
all_possible_corners = []
for i, row in enumerate(INPUT):
    # print(f"i, row: {i}, row: {row}")
    for j, column in enumerate(row):
        # print(f"j, column: {j}, column: {column}")
        if column == "#":
            all_possible_corners.append((i, j))
# print(all_possible_corners)

# for corner in all_possible_corners:
for first, second in combinations(all_possible_corners, 2):
    # Use first and second to define a vector
    r1, c1 = first
    r2, c2 = second
    dr, dc = None, None
    if r2 >= r1:
        dr = r2 - r1
    if c2 > c1:
        dc = c2 - c1
    if dr is not None and dc is not None:
        third = r1 + dr + dc, c1 + dc - dr
        fourth = r1 + dc, c1 - dr
        if third in all_possible_corners and fourth in all_possible_corners:
            square_count += 1
            # print(first, second, third, fourth)

print(square_count)  # 1588
