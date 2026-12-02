# Verify: update-translations

## Reach it

Run `scripts/update-translations.sh` from the repository root.

## Drive it

```verify
bash -n scripts/update-translations.sh
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code.

## Gotchas

Each check's failure line names its fix; the block fails when the repository does not meet the check.
