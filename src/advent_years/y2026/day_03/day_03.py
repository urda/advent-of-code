"""
Copyright 2026 Peter Urda

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
"""

from typing import List

from ..day_meta import DayMeta


class Day03(DayMeta):
    """
    Advent of Code 2026, Day 03
    """

    tree = '#'

    @classmethod
    def solve_day(cls) -> List[str]:
        raw_data = cls.get_lines_as_list_string('day_03.txt')

        return [
            str(cls.compute_part_1(raw_data)),
            str(cls.compute_part_2(raw_data)),
        ]

    @classmethod
    def compute_part_1(cls, data: List[str]) -> int:
        """
        Parse the data and compute for Day 03.
        :param data: The data from Advent of Code.
        :returns: The result for Part 1.
        """
        squares_found = 0
        height = len(data)
        width = len(data[0])
        for row_idx in range(height):
            for col_idx in range(width):
                # Not a tree, move on
                if data[row_idx][col_idx] != cls.tree:
                    continue
                # Tree detected, square check
                for tr_ptr in range(col_idx + 1, width):
                    # Not a tree, move on
                    if data[row_idx][tr_ptr] != cls.tree:
                        continue
                    # Tree detected, compute square size and check down
                    square_size = tr_ptr - col_idx
                    row_ptr = row_idx + square_size
                    if row_ptr >= height:
                        continue
                    if (data[row_ptr][col_idx] == cls.tree
                            and data[row_ptr][tr_ptr] == cls.tree):
                        squares_found += 1
        return squares_found

    @classmethod
    def compute_part_2(cls, data: List[str]) -> int:
        """
        Parse the data and compute for Day 03.
        :param data: The data from Advent of Code.
        :returns: The result for Part 2.
        """
        squares_found = 0
        height = len(data)
        width = len(data[0])
        for row_idx in range(height):
            for col_idx in range(width):
                if data[row_idx][col_idx] != cls.tree:
                    continue
                # Tree detected, square (rotated or not) check for next corner
                for b_row in range(row_idx, height):
                    for b_col in range(col_idx + 1, width):
                        if data[b_row][b_col] != cls.tree:
                            continue
                        # What's our steps?
                        diff_col = b_col - col_idx
                        diff_row = b_row - row_idx
                        # OOB Checks
                        bottom_row = b_row + diff_col
                        left_col = col_idx - diff_row
                        if bottom_row >= height or left_col < 0:
                            continue
                        # Corner Checks
                        left_cell = data[row_idx + diff_col][left_col]
                        right_cell = data[bottom_row][b_col - diff_row]
                        if left_cell == cls.tree and right_cell == cls.tree:
                            squares_found += 1
        return squares_found
