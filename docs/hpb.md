# Henry Plate Builder - `HPB`

The `HPB` pre-stages an advent day: the day package, the solution file,
and the test file. It also bootstraps a brand-new year on first use, and
the menu discovers the new day automatically. No registry edit is needed.

## Quick form

```bash
make day YEAR=2026 DAY=1
```

## Interactive form

```bash
make utils
```

```text
[HPB]

Enter an advent year number: 2026
Enter an advent day number: 1
~~~ Will use value '1' ~~~

This operation is ** D E S T R U C T I V E ** are you sure ?
Enter "Y" to continue, anything else quits: Y

OK I warned you.

Creating "src/advent_years/y2026/day_01/__init__.py" ...
Creating "src/advent_years/y2026/day_01/day_01.py" ...
Creating "tests/advent_years/y2026/test_day_01.py" ...
Updating "src/advent_years/y2026/__init__.py" ...
```

For a year that does not exist yet, the bootstrap also creates:

```text
src/advent_years/y2026/__init__.py
src/advent_years/y2026/day_meta.py
tests/advent_years/y2026/__init__.py
```

## After the plates land

1. Paste your puzzle input into `data/<year>/day_<NN>.txt`.
2. Solve the day in the generated `compute_part_*` methods.
3. Commit:

```bash
git add .
git commit -m "[Day XX] Pre-stage"  # Where XX is your Day number 01-25
```

The generated test asserts a placeholder value, so `make test` fails
until the day has a real solution. That is intentional.
