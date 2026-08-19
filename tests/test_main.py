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

from main import run_direct


class TestRunDirect(TestCase):
    def test_known_year_and_day_returns_zero(self):
        expected = 0

        actual = run_direct(['2025', '1'])

        self.assertEqual(expected, actual)

    def test_unknown_year_returns_one(self):
        expected = 1

        actual = run_direct(['1999', '1'])

        self.assertEqual(expected, actual)

    def test_non_numeric_arguments_return_one(self):
        expected = 1

        actual = run_direct(['year', 'day'])

        self.assertEqual(expected, actual)
