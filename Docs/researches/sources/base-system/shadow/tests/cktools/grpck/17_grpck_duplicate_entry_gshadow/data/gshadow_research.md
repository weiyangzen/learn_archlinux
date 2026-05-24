# Research: sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/data/gshadow

Source group: `group-004887-781ab6ef3179`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/data/gshadow`

### Purpose
Fixture data representing an `/etc/gshadow`-style file for the `shadow` test case `17_grpck_duplicate_entry_gshadow`. It is used to drive `grpck` behavior checks around group-shadow consistency/validation.

### Important symbols / configuration
- Record format is `group:passwd:admins:members`.
- Most system groups use `*` in passwd field and empty admins/members (`root:*::`, `daemon:*::`, etc.).
- Two entries use `x` (`crontab:x::`, `Debian-exim:x::`), likely to exercise alternate valid passwd marker handling.
- Final entry: `foo:*::bin`
  - Group `foo`
  - Member list includes `bin`
  - This stands out as the only explicit member assignment in this fixture.

### Dependencies
- Consumed by `grpck` test harness under `tests/cktools`.
- Semantically depends on `grpck` parser/validator rules for gshadow syntax.
- Likely paired with a corresponding `group` fixture in the same test case (not shown here), since `grpck` commonly cross-checks `/etc/group` and `/etc/gshadow`.

### Integration role
- Acts as deterministic input for a negative/edge-case test suite item named “duplicate entry gshadow”.
- Provides many baseline system-group entries plus one custom entry (`foo`) to trigger or isolate a specific validation path.

### Risks / edge cases
- From this file alone, no obvious same-name duplicate lines are visible; the “duplicate” condition may rely on another fixture file or harness setup.
- Mixed passwd markers (`*` and `x`) can affect validation paths if parser expectations are strict.
- Heavy use of empty admins/members fields can mask bugs if test expectations assume richer membership data.

### Study notes
- Read this together with the sibling `group` fixture and the test driver/assertions for case `17_*`.
- Confirm what “duplicate entry” means in this scenario: duplicate group name within gshadow vs mismatch/duplication across group↔gshadow.
- Track whether `foo:*::bin` is the intended trigger (member reference to `bin`) or just extra coverage data.

