.PHONY: install test clean docs

install:
	pip install -e .

test:
	python -m pytest package_name/test/

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

docs:
	echo "Documentation generation placeholder"
