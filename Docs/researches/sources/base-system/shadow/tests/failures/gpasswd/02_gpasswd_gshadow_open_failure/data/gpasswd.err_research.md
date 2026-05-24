# Research: sources/base-system/shadow/tests/failures/gpasswd/02_gpasswd_gshadow_open_failure/data/gpasswd.err

Source group: `group-005228-c2a1557f6d3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/02_gpasswd_gshadow_open_failure/data/gpasswd.err`

**Purpose**
- Golden stderr fixture for a negative test where `gpasswd` fails to open `/etc/gshadow`.

**Important symbols/configuration**
- `open FAILURE /etc/gshadow 2 ...`
- `gpasswd: cannot open /etc/gshadow`
- The `2` in the first line indicates the expected open error code captured by the harness (commonly `ENOENT`).

**Dependencies**
- Consumed by the test harness for `shadow` failure tests (exact harness logic not shown here).
- Coupled to `gpasswd` error text format and path `/etc/gshadow`.

**Integration role**
- Verifies failure-path behavior and user-facing diagnostics when the shadow group file is unavailable.
- Acts as a regression guard for stderr wording and open-failure reporting.

**Risks**
- Brittle against upstream message wording changes, formatting differences, or localization.
- Hardcoded absolute path may fail if tests run in differently mocked filesystem layouts.
- Numeric error expectation can break across harness/platform differences if formatting changes.

**Study notes**
- Compare with sibling fixtures in `tests/failures/gpasswd/*` to map harness conventions (`open FAILURE ...` prefix vs raw tool stderr).
- Check whether matching is exact/full-line or substring-based to assess maintenance cost of message changes.

