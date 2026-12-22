""" Day 4: Perilous Pier """

from itertools import product
import re

with open("day4_input.txt", encoding="utf-8") as f:
    puzzle_input = f.read().splitlines()

day4a_test_input1 = "rgbrgbrgbr"  # 3 (rgb)
day4a_test_input2 = "?rv"  # 2 (vr)
day4a_test_input3 = "o??v???y"  # 5 (o?yv?)
day4a_test_input4 = "??bg?v??"  # 4 (?vbg)
day4a_test_input5 = "??b?????"  # 1 (b)
day4a_test_input6 = "???"  # 1 (any single letter)
day4b_test_input = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"

day4a_test_inputs = [day4a_test_input1, day4a_test_input2, day4a_test_input3, day4a_test_input4, day4a_test_input5, day4a_test_input6]

INPUT = [day4b_test_input]


# Part 1

placeholder = "?"
colors = ["r", "o", "y", "g", "b", "v"]


def build_barcode_from_instructions(fragment: str, code: str) -> str:
    quotient, remainder = divmod(len(code), len(fragment))
    barcode = fragment
    barcode *= quotient
    if remainder:
        barcode += barcode[:remainder]
    return barcode

# Replaced with regex
# def compare_barcode_to_input(test_barcode: str, original_barcode: str) -> bool:
#     for i, char in enumerate(original_barcode):
#         if char != "?" and char != test_barcode[i]:
#             return False
#     return True


instruction_count = 0
match_count = 0
for damaged_barcode in INPUT:
    reading_frame = 1
    match = False
    while reading_frame <= len(damaged_barcode) and not match:
        frame = damaged_barcode[:reading_frame]
        num_placeholders = frame.count(placeholder)
        for combo in product(colors, repeat=num_placeholders):
            candidate = frame
            # Replace one at a time in a loop.
            for color in combo:
                candidate = candidate.replace(placeholder, color, 1)
            constructed_barcode = build_barcode_from_instructions(candidate, damaged_barcode)
            regex = re.escape(damaged_barcode).replace(re.escape(placeholder), ".")
            if bool(re.fullmatch(regex, constructed_barcode)):
                # print(f"Frame: {frame}")
                # print(f"Candidate: {candidate}")
                # print(f"Constructed barcode: {constructed_barcode}")
                match = True
                match_count += 1
                instruction_count += len(candidate)
                break
        reading_frame += 1

print(match_count)  # 3983
print(instruction_count)  # 7909
