# Verify: intcomma

## Reach it

Import the package and call `humanize.intcomma`. Its reference page is `docs/number.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.intcomma(1000) == '1,000'"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
