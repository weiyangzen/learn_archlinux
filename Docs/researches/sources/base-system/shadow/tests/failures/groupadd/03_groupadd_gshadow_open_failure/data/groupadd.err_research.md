# Research: sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/data/groupadd.err

Source group: `group-005267-bfbc1ddd281d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/data/groupadd.err`

- **Purpose**: Captures expected stderr output for a negative test where `groupadd` fails to open `/etc/gshadow`.
- **Important symbols/configuration**:
  - `open FAILURE /etc/gshadow 2 ...`
  - `groupadd: cannot open /etc/gshadow`
  - The `2` appears to be an error code from the failing open path (likely an errno-style value; exact mapping is not confirmed in this file alone).
- **Dependencies**:
  - Runtime behavior of `groupadd` from shadow utilities.
  - Presence/permissions/state of `/etc/gshadow` in the test harness environment.
  - Test framework comparing actual stderr against this fixture.
- **Integration role**:
  - Acts as a golden error-output fixture for `03_groupadd_gshadow_open_failure`.
  - Verifies user-facing diagnostics when gshadow cannot be opened.
- **Risks**:
  - Brittle against wording/format changes in `groupadd` error messages.
  - Locale differences could break string matching if tests are not locale-pinned.
  - If errno formatting changes, the `open FAILURE ... 2 ...` line may drift.
- **Study notes**:
  - Check the corresponding test driver/assert logic to see whether matching is exact or regex-based.
  - Confirm test environment setup that intentionally triggers this open failure (missing file vs permission denial).

