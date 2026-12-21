""" Day 2: Fulminating Farmland """

from collections import defaultdict

puzzle_input = []
test_input = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]
INPUT = puzzle_input

with open("day1_input.txt", encoding="utf-8") as f:
    for line in f:
        puzzle_input.append(int(line))

id_counts = defaultdict(int)

for _id in INPUT:
    if _id not in id_counts:
        id_counts[_id] += 1
    else:
        id_counts[_id] += 1

# print(id_counts)

# Part 1

sorted_id_counts_desc = dict(sorted(id_counts.items(), key=lambda item: item[1], reverse=True))
# faster version:
# from operator import itemgetter
# sorted_id_counts = dict(sorted(id_counts.items(), key=itemgetter(1)))
# print(sorted_id_counts_desc)

first, second, third, *rest = sorted_id_counts_desc
product = first * second * third
print(product)  # 208811148

# Part 2

sorted_id_counts_asc = dict(sorted(id_counts.items(), key=lambda item: item[1]))
# faster version:
# from operator import itemgetter
# sorted_id_counts = dict(sorted(id_counts.items(), key=itemgetter(1)))
# print(sorted_id_counts_asc)

first, second, third, *rest = sorted_id_counts_asc
product = first * second * third
print(product)  # 36672000
