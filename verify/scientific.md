# Verify: scientific

## Reach it

Import the package and call `humanize.scientific`. Its reference page is `docs/number.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert '10' in humanize.scientific(1000)"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
