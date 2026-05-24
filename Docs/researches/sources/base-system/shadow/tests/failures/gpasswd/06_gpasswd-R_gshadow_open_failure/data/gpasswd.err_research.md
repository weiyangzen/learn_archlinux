# Research: sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/data/gpasswd.err

Source group: `group-005240-61304266f2dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/data/gpasswd.err`

**Purpose**
- This file is an expected-error fixture for a failure-path test of `gpasswd` (likely the `-R` scenario indicated by the directory name).
- It records the exact stderr lines the test expects when `/etc/gshadow` cannot be opened.

**Important symbols / configuration**
- `open FAILURE /etc/gshadow 2 ...`
  - Appears to encode an `open` failure event, target path, and errno `2` (`ENOENT`, “No such file or directory”).
- `gpasswd: cannot open /etc/gshadow`
  - User-facing error text from `gpasswd`.
- Implicit config dependency: test must run with deterministic locale/output formatting so string matching is stable.

**Dependencies**
- Depends on test harness behavior that compares emitted stderr to this fixture.
- Depends on `gpasswd` producing this exact wording/path in this scenario.

**Integration role**
- Serves as oracle data for a negative test under `shadow/tests/failures/...`.
- Helps guard regression in error handling/reporting when `gshadow` is inaccessible/missing.

**Risks**
- Brittle to message-text changes, localization, path changes, or errno-format differences.
- If `gpasswd` output changes intentionally, this fixture can fail even when behavior is acceptable.

**Study notes**
- Verify whether matching is exact or pattern-based in the surrounding test scripts.
- Check whether locale is forced (e.g., `LC_ALL=C`) to avoid flaky CI failures.
- Confirm whether errno `2` is intentionally required versus any open failure.

