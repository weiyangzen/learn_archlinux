# Research: sources/base-system/shadow/tests/usertools/02/useradd_change_default_GROUP/useradd.default

Source group: `group-007313-09d7976c4093`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/02/useradd_change_default_GROUP/useradd.default`

### Purpose
Test fixture for `useradd` defaults in a shadow test case focused on changing the default primary group behavior (`GROUP`). It provides a controlled `useradd.default` config rather than relying on host system defaults.

### Important symbols / configuration
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=65534`: key override in this fixture; sets default group ID when `-n` behavior requires default group fallback.
- `HOME=/home`: default base home directory.
- `INACTIVE=-1`: disables automatic account disable after password expiration.
- `EXPIRE=`: no default account expiry date.
- `SKEL=/etc/skel`: skeleton files source for new home directories.
- `CREATE_MAIL_SPOOL=no`: disables mail spool creation by default.
- Comment block documents normal semantics and distro context (e.g., Debian `100=users`) but active value here is `65534`.

### Dependencies
- Parsed by `useradd(8)` default-config loader (shadow user tools behavior).
- Semantics depend on system group database expectations for GID `65534` (often `nobody`/`nogroup`, naming varies by distro).
- Test harness likely stages this file into the path consumed by `useradd` during the test.

### Integration role
- Serves as deterministic input for `tests/usertools/02/useradd_change_default_GROUP`.
- Verifies that changing default `GROUP` in config affects account creation behavior as expected.
- Also fixes other defaults (`HOME`, `SKEL`, mail spool behavior) to reduce environmental noise.

### Risks / edge cases
- `65534` meaning is platform-dependent; test assertions must target GID behavior, not group name assumptions.
- If harness fails to isolate config path, host `/etc/default/useradd` could contaminate results.
- `CREATE_MAIL_SPOOL=no` can influence side effects checked by broader user-creation tests.

### Study notes
- Core line to track in this case: `GROUP=65534`.
- Compare with sibling test assets that alter `GROUP` to understand expected parser/update behavior.
- Keep distinction clear between comments describing defaults and the active assignments at file end.

