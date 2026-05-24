# Research: sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/config/etc/default/useradd

Source group: `group-006119-f504e0a202a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a `groupdel` test scenario.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and isolated from host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell to verify default propagation paths.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default parent home directory for created users.
- `INACTIVE=12`: password inactivity grace period.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references; not active.

**Dependencies**
- Parsed by Shadow’s `useradd` implementation (not `groupdel` directly).
- Effective only if test harness mounts/copies this file into the runtime config root used by tools.
- Semantics depend on Shadow config parser and date handling logic.

**Integration role in this test area**
- Supports reproducible account/group setup before `groupdel` assertions.
- Helps ensure group-management tests are not affected by distro/system-wide `useradd` defaults.
- Likely part of a full synthetic `/etc` tree under `config/` consumed by the test runner.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail account creation if validation requires an existing shell.
- `EXPIRE=2007-12-02` can cause immediate-expired accounts in modern runs; useful for stress but may create brittle assumptions.
- `GROUP=10` is distro-dependent; in isolated fixtures this is fine, but unsafe to generalize.

**Study notes**
- Distinguish fixture intent vs production guidance: these values are deliberately “odd” for testing.
- Review how this fixture is injected (chroot/env var/runtime root) to understand whether `groupdel` tests depend on prior `useradd` calls.
- Cross-check neighboring test files for expectations tied to expiration/inactive behavior.

