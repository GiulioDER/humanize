# Verify: tr-tr

## Reach it

Call `humanize.i18n.activate('tr_TR')`; the messages load from its folder.

## Drive it

```verify
python -c "import humanize, datetime as dt; assert humanize.i18n.activate('tr_TR'); humanize.i18n.deactivate()"
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code. Activation fails when the locale has no folder.

## Gotchas

The block needs the compiled catalogs (humanize.mo, which are not tracked): compile them first as AGENTS.md says. A message the locale does not translate shows in English.
