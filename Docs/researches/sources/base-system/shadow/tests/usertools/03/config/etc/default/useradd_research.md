# Research: sources/base-system/shadow/tests/usertools/03/config/etc/default/useradd

Source group: `group-007320-502ac96209a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/03/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in the Shadow `usertools` test scenario (`03`).
- Simulates `/etc/default/useradd` so tests can validate account-creation behavior under known baseline settings.

**Important symbols / configuration**
- `GROUP=100`: default primary group when `-n` is used (comment notes Debian-style `users` mapping).
- `HOME=/home`: base directory for new user home paths.
- `INACTIVE=-1`: disables automatic account lock after password expiry (`-1` means no forced disable window).
- `EXPIRE=`: no default absolute account expiry date.
- `SKEL=/etc/skel`: skeleton source copied into new home.
- `CREATE_MAIL_SPOOL=yes`: enables mail spool creation for new accounts.
- `SHELL` is intentionally commented out; comments indicate low-level utility should remain general.

**Dependencies**
- Parsed by Shadow `useradd`.
- Depends on test environment providing expected paths (`/home`, `/etc/skel`) and group semantics for GID `100`.
- Behavior also interacts with command-line flags (`-n`, `-g`) that override/alter defaults.

**Integration role**
- Acts as deterministic policy input for this test case’s account provisioning path.
- Helps ensure `useradd` config parsing and default-resolution logic matches documented behavior.

**Risks / edge cases**
- `GROUP=100` is distro-specific; can be misleading outside Debian-like assumptions.
- `CREATE_MAIL_SPOOL=yes` may cause test variability if mail spool backend/path differs.
- Leaving `SHELL` unset means resulting shell may come from compiled defaults or other policy layers, which can hide portability issues.

**Study notes**
- Cross-check with nearby test cases for overridden `SHELL`, `EXPIRE`, or group behavior.
- Verify how `useradd` precedence works: CLI options vs `/etc/default/useradd` vs login defs.
- Good file to trace when diagnosing account-default regressions in Shadow usertools tests.

