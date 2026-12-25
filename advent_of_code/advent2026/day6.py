"""Day 6: Obscured Airfield"""

from collections import defaultdict

with open("day6_input.txt", encoding="utf-8") as f:
    puzzle_input = f.read().splitlines()

day6a_test_input = [
    "7-8",
    "6-9,8",
    "1-4,6",
    "5-7,6,2",
    "9-2,4",
    "3-1",
    "8-3",
]

INPUT = puzzle_input

all_nodes = defaultdict(list)
corners = []  # ['7', '4', '2', '3'] (test input)
edges = []  # ['8', '9', '1', '5'] (test input)

for instruction in INPUT:
    first_num, rest = instruction.split("-")
    connections = rest.split(",")
    for connection in connections:
        all_nodes[connection].append(first_num)
        all_nodes[first_num].append(connection)

while len(all_nodes) > 1:
    for node, connections in all_nodes.items():
        if len(connections) == 2:
            corners.append(node)
        elif len(connections) == 3:
            edges.append(node)

    nodes_to_remove = {
        node
        for node, connections in all_nodes.items()
        if node in corners or node in edges
    }

    if not nodes_to_remove:
        break

    all_nodes = {
        node: [
            connection
            for connection in connections
            if connection not in nodes_to_remove
        ]
        for node, connections in all_nodes.items()
        if node not in nodes_to_remove
    }

for key in all_nodes:
    print(int(key))  # 6 (test input), 1582 (puzzle input)
