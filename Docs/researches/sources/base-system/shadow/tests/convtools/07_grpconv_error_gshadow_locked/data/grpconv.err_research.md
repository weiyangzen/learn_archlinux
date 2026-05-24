# Research: sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/data/grpconv.err

Source group: `group-005049-548aa8fde8e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/data/grpconv.err`

### Purpose
This file is a golden error-output fixture for a `grpconv` test case where `gshadow` is already lock-blocked. It captures the exact stderr text expected when a stale/non-PID lock file exists.

### Important symbols / configuration
- Path literals in output:
  - `/etc/gshadow.lock`
  - `/etc/gshadow`
- Error conditions encoded by text:
  1. Lock file exists but has no PID.
  2. Lock acquisition fails and command aborts with retry-later guidance.

### Dependencies
- Used by the Shadow test harness for `convtools/07_grpconv_error_gshadow_locked`.
- Depends on stable wording from `grpconv` error paths (string-level matching likely).

### Integration role
- Acts as an assertion artifact: test compares actual `grpconv` stderr to this expected output.
- Verifies lock-handling behavior and user-facing diagnostics for stale/invalid lock scenarios.

### Risks
- Fragile to message wording changes, punctuation, or path-format changes.
- Locale/i18n differences could break tests if output is translated.
- Environment/path remapping in test runners could invalidate hardcoded `/etc/...` paths.

### Study notes
- This fixture documents two-step failure reporting: lock-file validation warning first, hard lock failure second.
- If related tests fail, inspect whether failure is behavioral (locking logic) vs. textual (message drift).

