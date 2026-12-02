# Verify: naturalsize

## Reach it

Import the package and call `humanize.naturalsize`. Its reference page is `docs/filesize.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.naturalsize(1000) == '1.0 kB'"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
