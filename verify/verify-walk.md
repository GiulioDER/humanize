# Verify: verify-walk

## Reach it

Run `scripts/verify_walk.py` from the repository root.

## Drive it

```verify
python scripts/verify_walk.py natural_list
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code.

## Gotchas

Each check's failure line names its fix; the block fails when the repository does not meet the check.
