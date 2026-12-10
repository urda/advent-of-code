#!/usr/bin/env python3
"""
Copyright 2021-2026 Peter Urda

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

The entry point for the ADVENT OF CODE!

Run with no arguments for the interactive menu, or jump straight to a
day with a year and day argument pair:

    ./src/main.py 2025 7
"""

import sys

from advent_utils.menu_utils import (
    build_menu_lookups,
    parse_int,
    print_day_prompt,
    print_exit,
    print_year_prompt,
)
from menu import build_menu_entries


def run_direct(argv: list[str]) -> int:
    """
    Solve one advent day straight from command line arguments.

    Args:
        argv: The two arguments, expected as [year, day].

    Returns:
        A process exit code, zero on success.
    """
    lookups = build_menu_lookups(build_menu_entries())

    year_arg = parse_int(argv[0])
    day_arg = parse_int(argv[1])

    loaded_year = lookups.get(year_arg)
    if not loaded_year or day_arg not in loaded_year:
        print(f'No solution found for year "{argv[0]}" day "{argv[1]}"')
        return 1

    loaded_year.get(day_arg).solve_day_and_print()
    return 0


if __name__ == '__main__':
    if len(sys.argv) == 3:
        sys.exit(run_direct(sys.argv[1:]))
    if len(sys.argv) != 1:
        print(f'Usage: {sys.argv[0]} [<year> <day>]')
        sys.exit(2)

    menu_options = build_menu_entries()

    lookups = build_menu_lookups(menu_options)
    year_option_parsed = print_year_prompt(list(menu_options.keys()))
    loaded_year = lookups.get(year_option_parsed)

    while True:
        menu_option_parsed = print_day_prompt()

        if menu_option_parsed == 0:
            print_exit()
        elif menu_option_parsed in loaded_year:
            loaded_year.get(menu_option_parsed).solve_day_and_print()
        else:
            print('Input not understood. Try again.')
