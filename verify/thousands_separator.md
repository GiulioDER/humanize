# Verify: thousands_separator

## Reach it

Import the package and call `humanize.thousands_separator`. Its reference page is `docs/i18n.md`.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.i18n.activate('de_DE'); assert humanize.thousands_separator() == '.'; humanize.i18n.deactivate()"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Its assertion checks one documented output.

## Gotchas

The block imports the installed package: run `python -m pip install -e .` first.
