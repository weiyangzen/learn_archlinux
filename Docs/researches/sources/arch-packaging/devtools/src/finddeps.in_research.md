# Research: sources/arch-packaging/devtools/src/finddeps.in

## Purpose
Searches an ABS-style source tree for PKGBUILDs depending on a given dependency name.

## Important Symbols / Config
- Input: single `depname` positional argument.
- Traverses all directories and sources each `PKGBUILD` found.
- Checks `depends`, `makedepends`, and `optdepends`.
- Strips version comparators (`<`, `>`, `=`) before equality match.

## Dependencies
`lib/common.sh`, `find`, shell PKGBUILD sourcing.

## Integration Role
Simple repo-wide impact analysis tool for dependency transitions and rebuild planning.

## Risks
- Sourcing arbitrary PKGBUILDs can execute shell code.
- Linear recursive scan can be slow on large trees.

## Study Notes
Output annotates dependency class (`depends`/`makedepends`/`optdepends`) for quick triage.
