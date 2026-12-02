# Verify: naturaltime

## Reach it

Import the package and call `humanize.naturaltime`. Its reference page is `docs/time.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.naturaltime(dt.datetime.now() - dt.timedelta(minutes=10)) == '10 minutes ago'"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
