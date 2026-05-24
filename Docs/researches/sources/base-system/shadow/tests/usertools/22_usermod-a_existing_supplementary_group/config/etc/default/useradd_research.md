# Research: sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/config/etc/default/useradd

Source group: `group-007396-222bca407e4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s user tools suite, specifically the `usermod -a` scenario with existing supplementary groups.
- Provides a controlled `/etc/default/useradd` baseline so test behavior is deterministic and not dependent on host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell value to verify default-shell handling paths.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: default post-expiry inactivity period.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented options document additional knobs (`SKEL`, `CREATE_MAIL_SPOOL`) but they are intentionally inactive in this fixture.

**Dependencies**
- Consumed by `useradd(8)` logic (and indirectly by test flows that create/modify users before `usermod` assertions).
- Depends on test harness mounting/using this config path as the effective `etc/default/useradd` during execution.

**Integration role**
- Acts as input configuration for setup steps in the `22_usermod-a_existing_supplementary_group` test case.
- Helps isolate whether group-append behavior (`usermod -a`) is affected by account-default policy values.

**Risks / edge considerations**
- `EXPIRE` is an old fixed date; if creation checks enforce expiry semantics strictly, accounts may be immediately expired, affecting downstream assertions.
- `SHELL=/bin/foobar` may fail in environments validating shell existence; useful for robustness tests but brittle if test assumptions differ.
- `GROUP=10` is distro-specific in meaning; safe for fixture determinism but not portable semantically.

**Study notes**
- This file is configuration-only, no executable logic.
- Key to understanding failures: distinguish defaults used only at `useradd` time vs. behavior under test (`usermod -a` on existing supplementary groups).

