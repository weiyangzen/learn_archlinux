# Research: sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/default/useradd

Source group: `group-007416-a13494345656`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults used in Shadow’s `usertools` test `27_usermod-G_locked_gshadow`.
- Forces deterministic account-creation defaults so the test can validate behavior independent of host `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell to verify `useradd` reads and applies configured default shell.
- `GROUP=10`: default primary group when `-n` is used (per comments); helps test group-assignment paths.
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: inactivity days after password expiry before account disable.
- `EXPIRE=2007-12-02`: explicit account expiry default (intentionally old/static for predictable test state).
- Commented knobs retained for completeness/documentation:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by Shadow `useradd` tooling during test execution.
- Semantics depend on `useradd(8)` handling of `/etc/default/useradd`.
- Interacts with test harness filesystem layout under `config/etc/default/`.

**Integration role**
- Provides controlled defaults that downstream test steps (likely `useradd` + `usermod -G` flows with locked `gshadow`) rely on.
- Supports reproducibility by avoiding distribution-specific runtime defaults.

**Risks / gotchas**
- `SHELL=/bin/foobar` may not exist in real systems; fine for fixture-driven tests but unsuitable for production-like configs.
- Historic `EXPIRE` date can cause immediate expiry behavior if reused outside intended test scope.
- `GROUP=10` is distro-dependent in meaning; comments note Debian mapping, but numeric GID portability is limited.

**Study notes**
- Comments mirror Debian/adduser terminology (`DHOME`, `USERS_GID`) and explain when `GROUP` is applied (`-n` path).
- Useful file for understanding how Shadow tests encode policy defaults as input fixtures rather than command flags.

