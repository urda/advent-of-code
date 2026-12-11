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

from unittest import TestCase

from advent_years.y2026 import Day03


class TestDay03(TestCase):
    part_1_cases = [
        (
            [
                '#...#',
                '.....',
                '.....',
                '.....',
                '#...#',
            ],
            1,
        ),
        (
            [
                '.#..#',
                '.....',
                '.....',
                '.#..#',
                '.....',
            ],
            1,
        ),
        (
            [
                '.....',
                '.....',
                '.##..',
                '.##..',
                '.....',
            ],
            1,
        ),
        (
            [
                '#.###',
                '.##.#',
                '##.##',
                '.#.#.',
                '.##.#',
            ],
            1,
        ),
        (
            [
                '#..#',
                '.##.',
                '.##.',
                '#..#',
            ],
            2,
        ),
        (
            [
                '#...#',
                '.....',
                '..#.#',
                '.....',
                '#.#.#',
            ],
            2,
        ),
        (
            [
                '#...#..',
                '.......',
                '..#...#',
                '.......',
                '#...#..',
                '.......',
                '..#...#',
            ],
            2,
        ),
        (
            [
                '.##..',
                '.##.#',
                '.....',
                '#.##.',
                '..##.',
            ],
            2,
        ),
        (
            [
                '#.#.#',
                '.....',
                '#.#.#',
                '.....',
                '#.#.#',
            ],
            5,
        ),
        (
            [
                '#####',
                '#####',
                '#####',
                '#####',
                '#####',
            ],
            30,
        ),
    ]

    part_2_cases = [
        (
            [
                '#...#',
                '.....',
                '.....',
                '.....',
                '#...#',
            ],
            1,
        ),
        (
            [
                '.#...',
                '....#',
                '.....',
                '#....',
                '...#.',
            ],
            1,
        ),
        (
            [
                '..#..',
                '.....',
                '#...#',
                '.....',
                '..#..',
            ],
            1,
        ),
        (
            [
                '....#..',
                '.......',
                '#......',
                '.......',
                '......#',
                '.......',
                '..#....',
            ],
            1,
        ),
        (
            [
                '#..#..#',
                '.......',
                '.......',
                '#..#..#',
                '.......',
                '.......',
                '#..#..#',
            ],
            6,
        ),
        (
            [
                '..#....',
                '....#..',
                '.#....#',
                '...#...',
                '#....#.',
                '..#....',
                '....#..',
            ],
            6,
        ),
        (
            [
                '#.###',
                '.##.#',
                '##.##',
                '.#.#.',
                '.##.#',
            ],
            5,
        ),
        (
            [
                '#######',
                '#######',
                '#######',
                '#######',
                '#######',
                '#######',
                '#######',
            ],
            196,
        ),
    ]

    def test_part_1(self):
        for index, (data, expected) in enumerate(self.part_1_cases):
            with self.subTest(case=index, expected=expected):
                actual = Day03.compute_part_1(data)
                assert expected == actual

    def test_part_2(self):
        for index, (data, expected) in enumerate(self.part_2_cases):
            with self.subTest(case=index, expected=expected):
                actual = Day03.compute_part_2(data)
                assert expected == actual
