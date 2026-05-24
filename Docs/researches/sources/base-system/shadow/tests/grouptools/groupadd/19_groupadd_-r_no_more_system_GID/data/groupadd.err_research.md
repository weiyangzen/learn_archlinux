# Research: sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/data/groupadd.err

Source group: `group-006085-4da6bfeef80c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/data/groupadd.err`

### Purpose
Expected stderr fixture for a `groupadd -r` test case where no system-range GID is available. It validates the exact failure path and user-facing diagnostic.

### Important symbols / configuration
- Message text: `groupadd: Can't get unique system GID (no more available GIDs)`
- Implied test scenario:
  - `-r` (system group creation mode)
  - System GID allocation range is exhausted (likely via test-specific `login.defs`/NSS setup in surrounding harness).

### Dependencies
- `groupadd` behavior from Shadow’s grouptools implementation.
- Test harness comparison logic that matches stderr output against this file.
- Locale/translation assumptions: this fixture expects English output.

### Integration role
This file is a golden-output artifact in the `19_groupadd_-r_no_more_system_GID` test data. The test passes only if runtime stderr matches this content, proving correct handling of system GID exhaustion.

### Risks
- Fragile against wording changes in upstream error strings.
- Fragile under non-`C` locales if harness does not force deterministic locale.
- Minor punctuation/capitalization changes can cause false test failures.

### Study notes
- When tracing failures, inspect where `groupadd` selects system GIDs and emits this error branch.
- Verify test environment pins GID min/max and locale to keep this fixture stable.
- If updating message text upstream, update this fixture and any related tests together.

