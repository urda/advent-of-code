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

from advent_years.y2026 import Day01


class TestDay01(TestCase):
    data = [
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

    def test_part_1(self):
        actual = Day01.compute_part_1(self.data)
        expected = 186276
        assert expected == actual

    def test_part_2(self):
        actual = Day01.compute_part_2(self.data)
        expected = 193050
        assert expected == actual
