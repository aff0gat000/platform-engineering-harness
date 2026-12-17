PYTHON ?= python3
.PHONY: test check example-test

test:
	$(PYTHON) -E -S -m unittest discover -s ./tests -t . -v

example-test:
	$(PYTHON) -E -S -m unittest discover -s ./examples/sample-service/tests -t ./examples/sample-service/tests -v

check: test example-test
	$(PYTHON) -E -S scripts/harness.py check examples/sample-service --ready
