# Research: sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/config/etc/default/useradd

Source group: `group-007855-7930de3b4a3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` default configuration parsing, specifically an **invalid `INACTIVE` value** case (`-2`). The directory name (`...default_INACTIVE_invalid2...`) indicates this file is meant to drive a negative/validation test path.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; may ensure shell validity is not the primary assertion or may co-exercise validation behavior.
- `GROUP=10`: default group when `-n` behavior is involved.
- `HOME=/tmp`: default home base for account creation.
- `INACTIVE=-2`: key test input; likely invalid in `useradd` semantics (common valid special value is `-1`).
- `EXPIRE=2007-12-02`: fixed historical expiry date, making behavior deterministic.
- Commented `SKEL` and `CREATE_MAIL_SPOOL`: present but inactive.

### Dependencies
- Consumed by Shadow’s `useradd` test harness as `/etc/default/useradd` in a controlled test root.
- Behavior depends on Shadow’s config parser and validation rules for `INACTIVE`, date parsing, and possibly shell/path checks.

### Integration role
Acts as a scenario-specific config payload for a regression/validation test in the `usertools/useradd` suite. It helps verify that invalid default inactivity settings are rejected or handled predictably.

### Risks
- If parser rules change (e.g., allowing broader negative ranges), expected test outcome may flip.
- Extra unusual fields (`SHELL=/bin/foobar`, old `EXPIRE`) can introduce side effects and make failure attribution less isolated to `INACTIVE`.
- Date-format or locale handling changes could create unrelated failures.

### Study notes
- Confirm expected verdict in the paired test script: hard error vs fallback/defaulting behavior.
- Compare with sibling fixtures (`invalid1`, valid `INACTIVE` cases) to map boundary conditions.
- Check whether `-1` is explicitly treated as “no inactivity lock” and `-2` as invalid boundary.

