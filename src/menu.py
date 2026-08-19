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

The entry point for the ADVENT OF CODE!
"""

import importlib
import pkgutil
import re

import advent_years
from advent_utils.popo import MenuDayOption

_YEAR_PACKAGE_PATTERN = re.compile(r'y\d{4}')
_DAY_PACKAGE_PATTERN = re.compile(r'day_\d{2}')


def build_menu_entries() -> dict[int, list[MenuDayOption]]:
    """
    Build the menu entries by scanning the 'advent_years' package.

    A year is any package named 'yNNNN'. A day is any package or module
    inside a year named 'day_NN' that exports a matching 'DayNN' class.
    The filesystem is the single source of truth: a new day appears in
    the menu with no registration step.

    Returns:
        A dict mapping each year to its sorted list of MenuDayOption
        entries.
    """
    menu_entries: dict[int, list[MenuDayOption]] = {}

    for year_info in pkgutil.iter_modules(advent_years.__path__):
        if not year_info.ispkg:
            continue
        if not _YEAR_PACKAGE_PATTERN.fullmatch(year_info.name):
            continue

        year = int(year_info.name.removeprefix('y'))
        year_package = importlib.import_module(
            f'advent_years.{year_info.name}',
        )

        day_options = []
        for day_info in pkgutil.iter_modules(year_package.__path__):
            # A day can be a package (day_07/) or a flat module
            # (day_07.py), so 'ispkg' is deliberately not checked. The
            # strict name pattern keeps helpers like day_meta out.
            if not _DAY_PACKAGE_PATTERN.fullmatch(day_info.name):
                continue

            day_id = int(day_info.name.removeprefix('day_'))
            day_package = importlib.import_module(
                f'advent_years.{year_info.name}.{day_info.name}',
            )
            # A module without its matching class is not a day; skip it
            # instead of crashing the whole menu on one rogue package.
            day_class = getattr(day_package, f'Day{day_id:02}', None)
            if day_class is None:
                continue
            day_options.append(MenuDayOption(day_id, day_class))

        menu_entries[year] = sorted(
            day_options,
            key=lambda day_option: day_option.day_id,
        )

    return menu_entries
