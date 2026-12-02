# Verify: metric

## Reach it

Import the package and call `humanize.metric`. Its reference page is `docs/number.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.metric(1500, 'V') == '1.50 kV'"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
