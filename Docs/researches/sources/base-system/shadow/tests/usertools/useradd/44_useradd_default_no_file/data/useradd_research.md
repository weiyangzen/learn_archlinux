# Research: sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/data/useradd

Source group: `group-007872-5c547b453daa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/data/useradd`

### Purpose
Fixture file defining `useradd` default settings for a Shadow test case (`44_useradd_default_no_file`). It provides deterministic baseline values that the test can load and compare against behavior when default config handling is exercised.

### Important Symbols / Configuration
- `GROUP=100`: default primary group ID/name target for new users in this test context.
- `HOME=/toto`: base/default home directory prefix/path used by `useradd`.
- `INACTIVE=-1`: password inactivity disabled (common Shadow semantic for “no forced disable”).
- `EXPIRE=`: no default account expiration date.
- `SHELL=`: empty default shell (lets test verify fallback/empty handling).
- `SKEL=/etc/skel`: skeleton directory for home initialization.
- `CREATE_MAIL_SPOOL=no`: do not create mailbox spool by default.

### Dependencies
- Consumed by Shadow `useradd` test harness and parser for defaults files.
- Semantics depend on Shadow’s `useradd` defaults parsing logic (and possibly fallback precedence with `/etc/default/useradd` behavior in test scaffolding).

### Integration Role
Acts as controlled input data for a specific test scenario focused on default-file behavior. It helps isolate how `useradd` interprets explicit defaults, especially empty values (`EXPIRE`, `SHELL`) and toggles (`CREATE_MAIL_SPOOL`).

### Risks / Edge Cases
- Empty assignments (`EXPIRE=`, `SHELL=`) are parser-sensitive; whitespace or parser regressions can alter meaning.
- `GROUP=100` assumes stable interpretation of numeric group defaults in test environment.
- Nonstandard `HOME=/toto` may expose path-joining assumptions or platform-specific behavior.

### Study Notes
- Compare this fixture with adjacent `useradd` test data files to understand precedence rules and “missing file vs provided file” behavior.
- Track how test assertions treat empty `SHELL`/`EXPIRE` (true empty vs fallback default).
- Confirm whether `CREATE_MAIL_SPOOL=no` is validated via side effects (no spool creation) or config introspection only.

