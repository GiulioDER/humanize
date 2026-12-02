# Verify: naturaldelta

## Reach it

Import the package and call `humanize.naturaldelta`. Its reference page is `docs/time.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.naturaldelta(dt.timedelta(minutes=1)) == 'a minute'"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
