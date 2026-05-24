# Research: sources/base-system/shadow/tests/usertools/02/useradd_change_default_SHELL/useradd.default

Source group: `group-007316-1287cc116d8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/02/useradd_change_default_SHELL/useradd.default`

### Purpose
Test fixture for `useradd` defaults in the Shadow test suite, specifically for a case about changing/verifying default `SHELL` handling.  
It defines a deterministic `useradd.default` config used during the test.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Key test input: intentionally nonstandard shell path, likely to verify that `useradd` reads and applies the configured default shell.
- `GROUP=100`
- `HOME=/home`
- `INACTIVE=-1`
- `EXPIRE=`
- `SKEL=/etc/skel`
- `CREATE_MAIL_SPOOL=no`

Comments also document expected semantics (e.g., `-n` behavior, default primary group creation), but active values are the uncommented assignments near the end.

### Dependencies
- Consumed by Shadow `useradd(8)` tooling/tests that load a `useradd.default`-style config file.
- Depends on test harness behavior that points `useradd` to this fixture rather than host system defaults.

### Integration role
- Provides stable baseline defaults for one test scenario under:
  - `tests/usertools/02/useradd_change_default_SHELL/`
- Supports isolation: prevents host `/etc/default/useradd` values from affecting expected outcomes.

### Risks / gotchas
- `SHELL=/bin/foobar` may not exist; this is fine for config-read tests but could break tests that require executable shell validation.
- `GROUP=100` is distro-dependent in real systems; test must remain hermetic and not assume host group mappings.
- `CREATE_MAIL_SPOOL=no` can affect expected side effects (mail spool creation), so assertions must align.

### Study notes
- Distinguish **documentation comments** from effective settings; only uncommented key-value lines control behavior.
- For this test family, track how `useradd` resolves defaults precedence (fixture vs command flags vs compiled defaults).

