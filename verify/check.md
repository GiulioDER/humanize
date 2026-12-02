# Verify: check

## Reach it

Run `scripts/check` from the repository root.

## Drive it

```verify
python scripts/map_check.py && python scripts/doc_check.py
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code.

## Gotchas

Each check's failure line names its fix; the block fails when the repository does not meet the check.
