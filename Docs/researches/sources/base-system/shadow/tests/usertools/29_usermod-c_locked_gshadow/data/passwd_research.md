# Research: sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/data/passwd

Source group: `group-007425-b10b2054cbd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/data/passwd`

### Purpose
Static `/etc/passwd` fixture used by a `shadow` usertools test case (`29_usermod-c_locked_gshadow`) as baseline account data.

### Important symbols / configuration
- Colon-separated passwd records in standard 7-field format: `name:passwd:uid:gid:gecos:home:shell`.
- `x` in password field indicates shadow-backed passwords.
- System accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) establish realistic background state.
- Key non-system account:  
  - `foo:x:1000:1000:new comment:/home/foo:/bin/false`
  - Notable for UID/GID 1000 and GECOS/comment value `new comment` (likely relevant to `usermod -c` behavior under test).

### Dependencies
- Consumed by test harness/scripts in the `shadow` test suite.
- Parsed by libc/shadow tooling semantics for passwd files (line format, field ordering, numeric IDs).
- Coupled with sibling fixture files in the same test dataset (for example `group`, `shadow`, `gshadow`) to model full account state.

### Integration role
Provides initial account database state for this specific test scenario; expected test behavior is validated against transformations from this exact input.

### Risks
- Fixture brittleness: tests may depend on exact usernames, IDs, and line ordering.
- Portability sensitivity: embedded Debian-style service users may not mirror other distro defaults, but are safe as fixture data if isolated.
- Minor format errors (missing fields/newline/extra delimiters) would break parser-driven tests.

### Study notes
- This file is data-only; no executable logic.
- For analysis of test intent, pair with the corresponding test script and sibling fixture files in `29_usermod-c_locked_gshadow/data/`.


