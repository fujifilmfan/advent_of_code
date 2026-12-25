"""Day 5: Rhythmic Factory

I asked about dynamic state-space searches versus depth-first searches.

Dynamic state-space search describes what you are exploring (an implicit graph generated on the fly), while Depth-First Search (DFS) is how you explore it (a specific traversal strategy using a LIFO stack or recursion). They are not competing alternatives; rather, DFS is one of the primary algorithms used to execute a dynamic state-space search.

How They Relate

• Dynamic State-Space Search (The Problem/Representation). Instead of storing a massive, pre-built graph or tree in memory, states and transitions are computed dynamically as the algorithm runs. You start with an initial state and apply rules, actions, or functions to generate valid child states only when you visit a node.
• Depth-First Search (The Traversal Strategy). DFS dictates the order in which you explore those states. It commits to one path, generating and diving deeper into child states until it hits a dead end, a goal, or a pruning condition, then backtracks to try the next branch.
"""

from itertools import product


def nine(value: str) -> str:
    int_value = int(value)
    if int_value == 0:
        new_value = 9
    else:
        new_value = int(f"{int_value}{9}")
    return str(new_value)


def times_nine(value: str) -> str:
    new_value = int(value) * 9
    return str(new_value)


def divide_two(value: str) -> str:
    new_value = int(value) // 2
    return str(new_value)


def one_to_nine(value: str) -> str:
    return value.replace("1", "9")


def octal(value: str) -> str:
    return f"{int(value):o}"


def bksp(value: str) -> str:
    if len(value) == 1:
        return "0"
    return value[:-1]


def two(value: str) -> str:
    int_value = int(value)
    if int_value == 0:
        new_value = 2
    else:
        new_value = int(f"{int_value}{2}")
    return str(new_value)


def five(value: str) -> str:
    int_value = int(value)
    if int_value == 0:
        new_value = 5
    else:
        new_value = int(f"{int_value}{5}")
    return str(new_value)


def times_six(value: str) -> str:
    new_value = int(value) * 6
    return str(new_value)


def times_seven(value: str) -> str:
    new_value = int(value) * 7
    return str(new_value)


def zero_to_nine(value: str) -> str:
    return value.replace("0", "9")


day5a_test_input = [nine, times_nine, divide_two, one_to_nine, bksp, octal]  # 4268
puzzle_input = [
    two,
    times_six,
    zero_to_nine,
    divide_two,
    five,
    one_to_nine,
    bksp,
    octal,
    times_seven,
]

INPUT = puzzle_input
MAX_DEPTH = 3
START = "0"

possible_numbers = set()

for combo in product(INPUT, repeat=3):
    button_1, button_2, button_3 = combo
    result_1 = button_1(START)
    result_2 = button_2(result_1)
    result_3 = button_3(result_2)
    possible_numbers.add(int(result_3))

total = sum(possible_numbers)
print(len(possible_numbers))  # 22 (test input), 92 (puzzle input)
# print(sorted(possible_numbers))
print(total)  # 4268 (test input), 19034 (puzzle input)


# Part 2


# Depth-first, dynamic state-space search.
def find_all_microwave_inputs():
    visited = set()
    stack = [(button, START) for button in INPUT]

    while stack:
        button, current_input = stack.pop()
        result = button(current_input)
        if len(result) <= 4 and int(result) not in visited:
            visited.add(int(result))
            stack.extend([(button, result) for button in INPUT])
        else:
            continue

    combination_sum = sum(visited)
    print(len(visited))  # 8040 (test input), 8892 (puzzle input)
    print(combination_sum)  # 35332647 (test input), 41401153 (puzzle input)


find_all_microwave_inputs()

# This version works for Part 1. Not the commented-out check on prior visitation.
# I'm not sure why it works for Part 2 with that check (the same numbers can
# be obtained through different button press combinations in Part 1 - is that
# not true in Part 2?).
# def find_all_microwave_inputs():
#     visited = set()
#     depth = 1
#     stack = [(button, START, depth) for button in INPUT]
#
#     while stack:
#         button, current_input, depth = stack.pop()
#         result = button(current_input)
#         if len(result) <= 4 and depth <= MAX_DEPTH:  # and int(result) not in visited:
#             visited.add(int(result))
#             if depth < MAX_DEPTH:
#                 stack.extend([(button, result, depth + 1) for button in INPUT])
#         else:
#             continue
#
#     combination_sum = sum(visited)
#     print(len(visited))  # 8040 (test input)
#     print(combination_sum)  # 35332647 (test input)
