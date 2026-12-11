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
from collections import Counter
from typing import List

from ..day_meta import DayMeta


class Day02(DayMeta):
    """
    Advent of Code 2026, Day 02
    """

    links = {
        'r': 'o',
        'o': 'y',
        'y': 'g',
        'g': 'b',
        'b': 'v',
        'v': 'r',
    }

    ranks = ['r', 'v', 'b', 'g', 'y', 'o']

    @classmethod
    def solve_day(cls) -> List[str]:
        raw_data = cls.get_lines_as_string('day_02.txt').strip()

        return [
            str(cls.compute_part_1(raw_data)),
            str(cls.compute_part_2(raw_data)),
        ]

    @classmethod
    def compute_part_1(cls, data: str) -> int:
        """
        Parse the data and compute for Day 02.
        :param data: The data from Advent of Code.
        :returns: The result for Part 1.
        """
        curr_pointer = 'r'
        distance = 0
        for curr_instruction in data:
            curr_pointer = cls.links[curr_pointer]
            travel = 1
            while curr_pointer != curr_instruction:
                curr_pointer = cls.links[curr_pointer]
                travel += 1
            distance += travel
        return distance

    @classmethod
    def compute_part_2(cls, data: str) -> int:
        """
        Parse the data and compute for Day 02.
        :param data: The data from Advent of Code.
        :returns: The result for Part 2.
        """
        counts = Counter(data)
        new_program = []
        for ranked_char in cls.ranks:
            new_program.append(ranked_char * counts[ranked_char])

        return cls.compute_part_1(''.join(new_program))
