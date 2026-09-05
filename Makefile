test:
	python3 -m pytest 2>/dev/null || python3 -m unittest discover -s tests

validate:
	python3 schema/validate.py --verbose

demo:
	python3 examples/demo-run/run_demo.py

install:
	pip install -r requirements.txt

scaffold-dryrun:
	python3 scaffold.py --dry-run

all: test validate demo

.PHONY: test validate demo install scaffold-dryrun all
