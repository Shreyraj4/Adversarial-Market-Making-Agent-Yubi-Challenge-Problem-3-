PY ?= python3
export PYTHONPATH := src

.PHONY: run test bench clean

# One command: tests (invariants) + sample benchmark on held-out seeds, < 1 minute.
run: test
	$(PY) -m mm.bench --profile sample --jobs 2 --out results

test:
	$(PY) -m pytest -q tests

# Full evaluation (20 seeds x 5 regimes x in-dist/OOS x solo/arena + ablations), a few minutes.
bench:
	$(PY) -m mm.bench --profile full --jobs 2 --out results

clean:
	rm -rf results/*.md results/*.json .pytest_cache
