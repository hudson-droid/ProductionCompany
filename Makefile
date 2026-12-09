.PHONY: test smoke cost

test:
	python3 -m pytest -q tests

smoke:
	python3 -m pipeline smoke

cost:
	python3 models/cost_model.py > docs/02-COST-MODEL.md
