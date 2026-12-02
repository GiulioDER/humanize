# Verify: test

## Reach it

Runs on every push and pull request through `.github/workflows/test.yml`.

## Drive it

```verify
python -m pytest -q
```

The block must exit 0 when the feature works.

## Evidence

The pytest summary line, with the number of tests passed.

## Gotchas

Run `python -m pip install -e .` first; the benchmark tests need pytest-benchmark.
