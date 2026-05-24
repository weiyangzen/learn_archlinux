# Research: sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/config/etc/default/useradd

Source group: `group-007851-eaa711ab0d31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/39_useradd_default_INACTIVE_invalid1/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s `useradd` test suite, specifically an invalid default `INACTIVE` value case (`INACTIVE=1a`). It simulates `/etc/default/useradd` input consumed by `useradd` to verify validation/error handling.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally odd shell path; likely irrelevant to this case but confirms parser tolerates arbitrary shell strings.
- `GROUP=10`: default group id when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=1a`: key invalid value under test (non-numeric suffix).
- `EXPIRE=2007-12-02`: valid-looking date, helps isolate failure to `INACTIVE`.
- Commented `SKEL` / `CREATE_MAIL_SPOOL`: present for realism; inactive in this fixture.

### Dependencies
- `useradd(8)` default-config parser for `/etc/default/useradd`.
- Test harness under `shadow/tests/usertools/useradd/...` that loads this fixture and asserts expected behavior.
- Likely interacts with account aging logic (`shadow`/`passwd` aging fields), but this file itself only provides input.

### Integration role
This file is a deterministic config input for test case `39_useradd_default_INACTIVE_invalid1`, contributing to negative-path coverage: ensuring invalid inactivity defaults are rejected (or handled per spec) rather than silently accepted.

### Risks / edge concerns
- Ambiguity risk: if parser behavior changes (strict vs permissive), expected test outcome may flip.
- Multiple “weird” values (`SHELL=/bin/foobar`) could mask root cause if test assertions are broad.
- Hardcoded historical `EXPIRE` date could trigger unrelated failures if code validates “past date” semantics in this path.

### Study notes
- Focus reading on how `useradd` parses `INACTIVE` from defaults and where numeric validation occurs.
- Compare with neighboring tests (`invalid2`, valid `INACTIVE`) to infer expected error class/message.
- Check whether failure is parse-time, option-merge-time, or account-creation-time.

