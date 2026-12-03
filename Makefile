.PHONY: setup core check lab presentation-check presentations topics source-topics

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

presentations:
	uv run --locked python scripts/build_presentations.py

topics:
	uv run --locked python scripts/run_topics.py

source-topics:
	uv run --locked python scripts/run_source_topics.py

.PHONY: site
site:
	uv run --locked python scripts/build_site.py
