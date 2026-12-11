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


class Day04(DayMeta):
    """
    Advent of Code 2026, Day 04
    """

    barcode_keys = {'r', 'o', 'y', 'g', 'b', 'v'}
    barcode_miss = '?'

    @classmethod
    def solve_day(cls) -> List[str]:
        raw_data = cls.get_lines_as_list_string('day_04.txt')

        return [
            str(cls.compute_part_1(raw_data)),
            str(cls.compute_part_2(raw_data)),
        ]

    @classmethod
    def compute_part_1(cls, data: List[str]) -> int:
        """
        Parse the data and compute for Day 04.
        :param data: The data from Advent of Code.
        :returns: The result for Part 1.
        """
        result = 0
        for barcode in data:
            # search 'n' ranges up to length
            for n in range(1, len(barcode) + 1):
                if cls._is_valid_length(barcode, n):
                    result += n
                    break
        return result

    @classmethod
    def compute_part_2(cls, data: List[str]) -> int:
        """
        Parse the data and compute for Day 04.
        :param data: The data from Advent of Code.
        :returns: The result for Part 2.
        """
        result = -1
        combined_barcode = ''.join(data)
        for n in range(1, len(combined_barcode) + 1):
            if cls._is_valid_length(combined_barcode, n):
                result = n
                break
        return result

    @classmethod
    def _is_valid_length(cls, barcode: str, n: int) -> bool:
        """
        Check if 'n' instructions can print the barcode.
        :param barcode: The barcode to print.
        :param n: The count of instructions to try.
        :returns: True when no instruction needs two letters.
        """
        verify_keys = {}
        for idx, curr_char in enumerate(barcode):
            if curr_char == cls.barcode_miss:
                continue
            instruction_idx = idx % n
            if instruction_idx not in verify_keys:
                verify_keys[instruction_idx] = curr_char
                continue
            if verify_keys[instruction_idx] != curr_char:
                return False
        return True
