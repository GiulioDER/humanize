# Verify: precisedelta

## Reach it

Import the package and call `humanize.precisedelta`. Its reference page is `docs/time.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.precisedelta(dt.timedelta(seconds=90)) == '1 minute and 30 seconds'"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
