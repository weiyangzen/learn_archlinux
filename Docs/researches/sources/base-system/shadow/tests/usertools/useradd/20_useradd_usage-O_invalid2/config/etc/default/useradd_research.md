# Research: sources/base-system/shadow/tests/usertools/useradd/20_useradd_usage-O_invalid2/config/etc/default/useradd

Source group: `group-007775-0bbf6124fd55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/20_useradd_usage-O_invalid2/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults in a negative/usage test (`...usage-O_invalid2`).  
It provides a controlled `/etc/default/useradd` so the test can exercise how `useradd` handles default values (and likely invalid override behavior in this scenario).

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path; likely used to trigger validation or error-path behavior.
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical, deterministic for tests).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references, documenting optional defaults not active in this fixture.

### Dependencies
- Parsed by `shadow`’s `useradd` implementation as `/etc/default/useradd`.
- Behavior may depend on system/group DB state (`GROUP=10`) and shell validation rules.
- Test harness likely mounts or injects this file into an isolated test root.

### Integration role
- Acts as deterministic input data for one specific `useradd` test case.
- Isolates default-resolution logic from host machine defaults so test expectations are reproducible.
- The unusual defaults (`/bin/foobar`, old `EXPIRE`) help force edge/invalid branches.

### Risks
- If test environment accidentally uses host `/etc/default/useradd`, this fixture’s intent is lost.
- `GROUP=10` can be environment-sensitive if group mappings differ and test is not fully isolated.
- Nonexistent shell path can cause failures that look like usage parsing issues unless assertions are precise.

### Study notes
- Read the paired test script/expected output for `20_useradd_usage-O_invalid2` to confirm which field is meant to trigger failure.
- Check whether this case validates parse-time config acceptance vs runtime account-creation rejection.
- Compare with neighboring `useradd` test configs to see which defaults are varied per case and why.

