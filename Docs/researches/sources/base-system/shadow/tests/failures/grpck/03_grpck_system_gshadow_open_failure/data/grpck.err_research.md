# Research: sources/base-system/shadow/tests/failures/grpck/03_grpck_system_gshadow_open_failure/data/grpck.err

Source group: `group-005334-09d7bf052b8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/grpck/03_grpck_system_gshadow_open_failure/data/grpck.err`

**Purpose**
- Golden stderr fixture for a negative `grpck` test case where opening `/etc/gshadow` fails.

**Important symbols/configuration**
- `open FAILURE /etc/gshadow 2 ...`
  - Encodes failed `open(2)` behavior and expected errno code `2` (`ENOENT`).
- `grpck: cannot open /etc/gshadow`
  - Expected user-facing diagnostic from `grpck`.

**Dependencies**
- Consumed by the Shadow test harness for `grpck` failure scenarios.
- Depends on stable wording/format of `grpck` error output and syscall-failure simulation setup.

**Integration role**
- Verifies that, under system-mode checks, `grpck` reports inability to open `/etc/gshadow` correctly.
- Acts as regression protection for error-path messaging and exit-path behavior.

**Risks**
- Fragile against changes in:
  - error message text/punctuation,
  - localization (non-English output),
  - errno rendering or harness formatting.
- If tool output changes intentionally, fixture will fail and must be updated in lockstep.

**Study notes**
- This file is expected output data, not executable logic.
- When triaging failures, compare this fixture with current stderr and locale/test environment settings first.

