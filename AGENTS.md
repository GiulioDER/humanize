# Agent guide

> **To build a feature:** run `scripts/new <kind> <id>` and copy the example it names; touch every
> place it lists; run `scripts/check` until it passes.
> **To fix a defect:** fix it, then run `scripts/check`. Read the rest of this file only when one
> of these commands sends you here.

Before the checks run, install the package with its test dependencies once:
`python -m pip install -e ".[tests]"`. The verify blocks
import the installed package, and the version module is generated at install time. The locale
blocks also need the compiled translation catalogs, which git does not track: run
`python -m pip install babel` and then `pybabel compile --directory src/humanize/locale --domain humanize`.

## Where things live

| What | Where |
|---|---|
| Public functions (one module each) | `src/humanize/` (`number.py`, `time.py`, `filesize.py`, `i18n.py`, `lists.py`) |
| Exports (the list of public functions) | `src/humanize/__init__.py`, the `__all__` list |
| Translations (one folder per locale, each holding `LC_MESSAGES/humanize.po`) | `src/humanize/locale/` |
| Tests | `tests/` |
| Reference documents (autodoc pages) | `docs/*.md`, README.md |
| CI workflows | `.github/workflows/` |
| The feature map (every feature, its files, its verify file) | `docs/features.toml`; readable page `docs/features.md` (generated) |
| How each feature is exercised | the `verify/` folder: one file per feature, named for its id |
| Glossary and decision records | not yet written: there is no glossary file and no decision-record folder |

## The three kinds of document

- **Live** documents describe the code as it is now: the README, `docs/*.md`, `CONTRIBUTING.md`,
  `RELEASING.md` and `verify/*.md`. The doc check keeps their links and backticked paths true;
  keeping their content true is the job of the feature's `change` recipe and of review.
- **Records** (dated plans, design specs) are true as of their date and carry a banner in their
  first five lines. There are none yet, and the doc check does not classify any file as one until
  `[contract] record_patterns` names it.
- **Evidence** (benchmark results, reports) is frozen: add to it, never edit a number in it.
  There is none yet.

## The standard a change must meet

1. Every public function is listed in `__all__` and has a reference entry in its module's page:
   see `src/humanize/lists.py` and `docs/lists.md`.
2. A function's change comes with a test in its module's test file, named for the function:
   see `tests/test_lists.py`, `test_natural_list`.
3. Every locale is a folder with a translation, and `humanize.i18n.activate` loads it: see
   `tests/test_i18n.py` and the `ko_KR` locale.
4. Every CI workflow and script is in the feature map with its files, and its `verify` file runs:
   see `.github/workflows/test.yml` (the starting example for CI workflows).
5. No suppression comment without a code and a reason, and no escape note: `scripts/map_check.py`
   enforces this on starting examples.

Rules 1 to 5 are the whole written standard. No writing-style rule is enforced: the repository
names none. Anything you would expect a reviewer to check beyond these is not checked here.

## How to build a new feature

Decide its `kind` and run `scripts/new <kind> <id>`. It names the starting example of that kind,
lists every place the change must touch, and writes the stub map entry and `verify` file. Copy the
example's structure: its files, its tests, its document and its `verify` file. Touch every listed
place, fill every stub, and run `scripts/check` until it passes.

## When you fix a defect

If the defect also exists in the example the feature was copied from, or the example's recipe would
have let it through, remove its cause in the same pull request, in the strongest place that stops it
for good, in this order: the structure, a type, a lint rule or check, the recipe, and only last the
example's own code. A feature that meets more of the standard than its kind's example may replace
it: move the `exemplar` mark in the same pull request.

## The checks, and how to run them

Run `scripts/check` (on Windows, `python scripts/check`). It rewrites the feature page, runs the
map check and the doc check, and walks the `verify` blocks of each verify file that changed. Each
failure line names its fix. Do not run the checkers by hand or read their source: the command is
the one way.

What CI runs:

| Check | Where in CI | Runs on |
|---|---|---|
| Map check and doc check (required) | `agent-check.yml`, job `map-and-docs` | every pull request |
| Verify walk (every `verify` block) | `agent-check.yml`, job `verify-walk` | every pull request, pushes to main, weekly; Linux, Windows and macOS |
| Test suite | `test.yml` | every push and pull request |
| Lint (pre-commit, mypy) | `lint.yml` | every push and pull request |

Locally, `scripts/check` covers the map and doc checks and any `verify` file that changed. The
test suite and lint run only in CI; run `python -m pytest -q` to test locally.

On Windows the verify walk runs its blocks in Git Bash, never the WSL launcher; set `BASH` to a
bash executable to choose another.

## Known gaps

- The doc check does not check style, glossary terms or decision records: the repository names no
  rules for them yet.
- The CI workflows' `verify` blocks only check that each file is present and names itself; CI itself
  runs the workflow.
- The checkers have no test suite of their own yet. Their checks are shown failing by deliberate
  breakage, not by a test file.
