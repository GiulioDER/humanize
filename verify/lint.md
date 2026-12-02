# Verify: lint

## Reach it

GitHub runs `.github/workflows/lint.yml` on the events its triggers name.

## Drive it

```verify
test -s .github/workflows/lint.yml && grep -q "name" .github/workflows/lint.yml
```

The block must exit 0 when the feature works.

## Evidence

The block's exit code: the workflow file exists and names itself.

## Gotchas

This block checks only that the file is present; CI runs the workflow itself.
