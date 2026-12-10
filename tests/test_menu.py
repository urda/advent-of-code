"""
Copyright 2025 Peter Urda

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

from advent_years.day_base import DayBase
from menu import build_menu_entries


class TestBuildMenuEntries(TestCase):
    def test_discovers_all_known_years(self):
        expected = {2015, 2021, 2022, 2023, 2025}

        actual = set(build_menu_entries().keys())

        self.assertTrue(expected.issubset(actual))

    def test_discovers_flat_module_days(self):
        expected = 21

        entries = build_menu_entries()
        actual = [day_option.day_id for day_option in entries[2021]]

        self.assertIn(expected, actual)

    def test_discovered_days_are_sorted_and_unique(self):
        entries = build_menu_entries()

        for year, day_options in entries.items():
            actual = [day_option.day_id for day_option in day_options]
            expected = sorted(set(actual))

            self.assertEqual(expected, actual, f'year {year}')

    def test_discovered_day_objects_are_day_base_subclasses(self):
        entries = build_menu_entries()

        for day_options in entries.values():
            for day_option in day_options:
                self.assertTrue(issubclass(day_option.day_object, DayBase))
