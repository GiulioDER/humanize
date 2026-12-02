# Verify: intword

## Reach it

Import the package and call `humanize.intword`. Its reference page is `docs/number.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.intword(1000000) == '1.0 million'"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
