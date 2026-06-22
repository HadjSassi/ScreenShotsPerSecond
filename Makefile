# Check if a virtual environment is active
VENV_ACTIVE := $(shell if [ -n "$$VIRTUAL_ENV" ]; then echo "true"; fi)

# Define the virtual environment directory
VENV_DIR := .venv

install:
	@if [ ! -d "$(VENV_DIR)" ]; then \
		echo ">>> Creating virtual environment..."; \
		python3 -m venv $(VENV_DIR); \
	fi
	@echo ">>> Activating virtual environment and installing dependencies..."
	@. $(VENV_DIR)/bin/activate; \
	pip install -r requirements.txt; \
	echo ">>> Installation complete."

run:
	@if [ "$(VENV_ACTIVE)" != "true" ]; then \
		echo ">>> Activating virtual environment..."; \
		. $(VENV_DIR)/bin/activate; \
	fi
	python -m core.main

clean:
	@echo ">>> Removing virtual environment and __pycache__ directories..."
	rm -rf $(VENV_DIR)
	find . -type d -name "__pycache__" -exec rm -r {} +
	echo ">>> Cleanup complete."

.PHONY: install run clean
