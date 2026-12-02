# Verify: natural_list

## Reach it

Import the package and call `humanize.natural_list`. Its reference page is `docs/lists.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.natural_list(['one', 'two', 'three']) == 'one, two and three'"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
