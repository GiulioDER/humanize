# Verify: new

## Reach it

Run `scripts/new` from the repository root.

## Drive it

```verify
python scripts/new widget no-such >/dev/null 2>&1 || test $? -eq 2
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code.

## Gotchas

Each check's failure line names its fix; the block fails when the repository does not meet the check.
