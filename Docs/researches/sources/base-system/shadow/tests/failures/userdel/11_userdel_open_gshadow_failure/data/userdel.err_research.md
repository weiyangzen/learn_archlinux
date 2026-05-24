# Research: sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/data/userdel.err

Source group: `group-005567-a2691f8c6a50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/data/userdel.err`

### Purpose
This file is an expected stderr fixture for a negative test case: `userdel` fails when `/etc/gshadow` cannot be opened.

### Important Symbols / Configuration
- `open FAILURE /etc/gshadow 2 ...`
  - Indicates a forced open failure on `/etc/gshadow` with errno `2` (`ENOENT`, “No such file or directory”).
- `userdel: cannot open /etc/gshadow`
  - Expected user-facing error line from `userdel`.

### Dependencies
- Test harness behavior that injects/records syscall failure text (`open FAILURE ...`).
- `shadow` test assertion logic likely compares command stderr against this file exactly or near-exactly.
- `userdel` error formatting in the shadow codebase.

### Integration Role
- Acts as golden output for `11_userdel_open_gshadow_failure`.
- Verifies that `userdel` surfaces a clear error when it cannot access `gshadow`.
- Helps prevent regressions in failure-path diagnostics.

### Risks
- Brittle against small wording/format changes in `userdel` messages.
- Potential locale sensitivity if tests are not forced to `C` locale.
- Prefix line (`open FAILURE ...`) may depend on harness internals and can break if instrumentation output changes.

### Study Notes
- This fixture confirms both low-level cause visibility (`open` failure) and high-level tool message (`userdel: cannot open ...`).
- If this test fails, inspect whether behavior changed or only message text changed; decide if update should be in code or fixture.

