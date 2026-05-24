# Research: sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/data/usage.out

Source group: `group-007768-2df15dac9dc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/data/usage.out`

### Purpose
Golden-output fixture for a `useradd` usage/error-path test. It captures the exact diagnostic expected when `-f` is used but shadow password support/data is unavailable.

### Important symbols/configuration
- Expected stderr line:
  - `useradd: shadow passwords required for -f`
- Implied test condition (from path name): `no_shadow_file` scenario.

### Dependencies
- `shadow` test harness compares command output against this file.
- `useradd` binary behavior and its localized/error-string implementation.

### Integration role
This file is part of regression coverage for CLI validation: it ensures `useradd` rejects `-f` without shadow-password prerequisites and emits the canonical message.

### Risks
- Message text coupling: even minor wording/punctuation changes will fail tests.
- Locale sensitivity risk if tests run outside a fixed `C`/English locale.
- If upstream intentionally updates phrasing, fixture must be updated in lockstep.

### Study notes
- Treat as a strict snapshot, not logic.
- When debugging failures here, check stderr source, locale settings, and whether the test scenario truly disables shadow file support.

