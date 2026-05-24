# Research: sources/base-system/shadow/tests/usertools/01/config/etc/default/useradd

Source group: `group-007307-7b88e286c98b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/01/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `useradd(8)` defaults file (`/etc/default/useradd`). It defines baseline account-creation behavior used by `usertools/01` tests, ensuring deterministic results independent of host distro defaults.

### Important symbols / configuration
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=100`: default primary group only when `useradd -n` is used (otherwise user-private group behavior applies).
- `HOME=/home`: base home directory prefix.
- `INACTIVE=-1`: do not auto-disable account after password expiry.
- `EXPIRE=`: no default account expiration date.
- `SKEL=/etc/skel`: skeleton files copied into new home.
- `CREATE_MAIL_SPOOL=no`: disables automatic mail spool creation.

### Dependencies
- Parsed by `useradd` from Shadow.
- Semantics rely on Shadow option handling (`-n`, `-g`, home creation, skeleton copy).
- Assumes presence/meaning of system paths like `/etc/skel`, `/home`, `/bin/sh`.

### Integration role
Used as controlled config input in test scenarios under `tests/usertools/01`, likely mounted/copied into test rootfs to validate `useradd` behavior against known defaults.

### Risks / edge cases
- `GROUP=100` is distro-specific; systems without GID 100 semantics may differ outside test harness.
- Empty `EXPIRE` and `INACTIVE=-1` can mask expiry-related regressions if tests expect stricter policy.
- `CREATE_MAIL_SPOOL=no` may diverge from environments that auto-create spool, affecting portability of expectations.
- Hardcoded paths (`/etc/skel`, `/bin/sh`) assume conventional filesystem layout.

### Study notes
- This file encodes policy defaults, not command-line logic; behavior changes usually come from `useradd` parser/execution code.
- When tracing test failures, check precedence between this file and CLI flags (`-D`, `-g`, `-n`, `-m`, `-k`, `-s`).
- Compare with distro `adduser` defaults only for context; Shadow `useradd` semantics are the authoritative behavior here.

