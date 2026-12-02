.PHONY: setup core check lab presentation-check

setup:
	uv sync --locked

core:
	uv run --locked python scripts/run_core.py
	uv run --locked python scripts/check_core.py

check:
	uv run --locked python scripts/check_core.py

lab:
	uv run --locked python -m jupyterlab

presentation-check:
	quarto --version
	cd presentations && quarto run _extensions/htmpres/htmpres.ts --help
