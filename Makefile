########################################################################################################################
# Variables
########################################################################################################################

CLEAN_TARGETS = ./htmlcov .coverage
PYTHON_PATH = ./src


########################################################################################################################
# `make help` Needs to be first so it is ran when just `make` is called
########################################################################################################################

.PHONY: help
help: # Show this help screen
	@grep -hE '^[a-zA-Z_-]+:.*# .*$$' ${MAKEFILE_LIST} |\
	sort -k1,1 |\
	awk 'BEGIN {FS = ":.*?# "}; {printf "\033[1m%-30s\033[0m %s\n", $$1, $$2}'

.PHONY: clean
clean: # Clean project files
	rm -rf $(CLEAN_TARGETS) && \
	find . | grep -E "(.pytest_cache|__pycache__|\.pyc|\.pyo$$)" | xargs rm -rf && \
	:

########################################################################################################################

.PHONY: run
run: # Run the CLI App
	uv run ./src/main.py

.PHONY: utils
utils: # Run the Utility Helper App
	uv run ./src/utils.py

.PHONY: day
day: # Pre-stage a new advent day (make day YEAR=2026 DAY=1)
	uv run ./src/utils.py hpb $(YEAR) $(DAY)

########################################################################################################################

# Linting Tools

.PHONY: lint
lint: # Run linting
	uv run ruff check $(PYTHON_PATH) ./tests

########################################################################################################################

.PHONY: test
test: # Run tests
	PYTHONPATH=$(PYTHON_PATH) uv run pytest \
	--verbose \
	--cov=advent_years \
	--cov=advent_utils \
	--cov-branch \
	--cov-report=html \
	--cov-report=term-missing \
	./tests/
