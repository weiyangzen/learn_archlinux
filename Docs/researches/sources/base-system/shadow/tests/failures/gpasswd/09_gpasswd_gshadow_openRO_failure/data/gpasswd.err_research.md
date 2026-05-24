# Research: sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/data/gpasswd.err

Source group: `group-005249-cdcc64490e04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/data/gpasswd.err`

### Purpose
Captures the expected stderr output for a negative test where `gpasswd` fails to open `/etc/gshadow` (read-only/open failure scenario).

### Important Symbols / Configuration
- `open FAILURE /etc/gshadow 0 ...`
  - Indicates the test harness simulated or detected an `open()` failure on `/etc/gshadow` (likely fd/flags context includes `0` from trace formatting).
- `gpasswd: cannot open /etc/gshadow`
  - User-facing error message that `gpasswd` must emit for this failure path.

### Dependencies
- Depends on `gpasswd` binary behavior and exact stderr wording.
- Depends on surrounding test harness/assertion logic that compares actual stderr with this fixture file.

### Integration Role
Serves as a golden-error fixture in the `failures/gpasswd/...` test case, validating correct handling/reporting when `gshadow` cannot be opened.

### Risks
- Brittle to message text changes (localization, punctuation, wording tweaks).
- If low-level trace prefix format changes (`open FAILURE ...`), tests may fail even if functional behavior is still correct.

### Study Notes
- This file alone does not reveal whether failure is induced via permissions, mount mode, or syscall mocking; that must be confirmed in sibling test driver/setup files.
- Useful for mapping expected UX/error contract of `gpasswd` in filesystem access failures.

