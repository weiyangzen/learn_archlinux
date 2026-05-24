# Research: sources/input/xkeyboard-config/changes/README.md

Source group: `group-022798-3f3283cec26d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/changes/README.md`

### Purpose
Defines the changelog-fragment workflow for `xkeyboard-config` using Towncrier. It standardizes how contributors record change notes per merge request so maintainers can generate `ChangeLog.md` automatically.

### Important Symbols / Configuration
- Fragment section directories:
  - `changes/models`
  - `changes/layouts`
  - `changes/options`
  - `changes/misc`
  - `changes/build`
- Fragment type suffixes:
  - `.breaking`
  - `.feature`
  - `.bugfix`
- Naming contract: `changes/SECTION/ID.FRAGMENT.md`
  - `ID` is GitHub issue number when available.
  - Otherwise starts with `+` and a unique identifier.
- Towncrier commands:
  - Draft only: `towncrier build --draft --version 2.99`
  - Finalize + delete fragments: `towncrier build --yes --version 2.99` (maintainers only)

### Dependencies
- External tool: `towncrier` (Python package from PyPI)
- Python environment with `python3 -m pip install towncrier`
- Upstream generated target: `../ChangeLog.md`

### Integration Role
Acts as contributor/maintainer process documentation for release-note hygiene. It links MR-level changes to release-level changelog output and enforces consistent categorization and tense/style conventions.

### Risks / Gotchas
- Typo in doc (“revelant”) suggests minor editorial drift; may reduce clarity.
- Inconsistent or incorrect fragment naming/placement can break or misclassify changelog generation.
- Running `--yes` prematurely can delete fragments before release.
- Manual uniqueness for `+...` IDs can still collide if conventions are weak.

### Study Notes
- This file is procedural, not runtime code; impact is on release process quality.
- Key thing to verify elsewhere: whether project CI validates fragment filenames/types.
- Good follow-up artifact to inspect: Towncrier configuration (`pyproject.toml` or `towncrier.toml`) to confirm section/type mapping matches this README.

