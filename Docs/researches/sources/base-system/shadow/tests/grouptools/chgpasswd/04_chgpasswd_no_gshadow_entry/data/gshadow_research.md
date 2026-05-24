# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/04_chgpasswd_no_gshadow_entry/data/gshadow

Source group: `group-005667-5f4017c58863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/04_chgpasswd_no_gshadow_entry/data/group`

**Purpose**
- Fixture for the test’s simulated `/etc/group` state: baseline group database entries used by `chgpasswd` during grouptools testing.

**Important symbols / configuration**
- Standard group file schema: `name:passwd-field:gid:members`.
- `x` in passwd field indicates shadowed group passwords (expected companion data in `gshadow`).
- Contains common system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with Debian-like GID assignments.

**Dependencies**
- Parsed by shadow-utils group database code (same format as real `/etc/group`).
- Coupled with sibling `data/gshadow` fixture for password/admin/member metadata.

**Integration role**
- Provides authoritative group list and GIDs; test logic likely mutates passwords via `chgpasswd` and validates cross-file consistency behavior.

**Risks / edge cases**
- If `group` and `gshadow` entries diverge, tools may error or auto-repair depending on code path.
- Debian-specific IDs may hide portability assumptions if reused outside this test harness.

**Study notes**
- No member lists are populated (all trailing fields empty), so coverage here is focused on password/shadow behavior rather than membership changes.


## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/04_chgpasswd_no_gshadow_entry/data/gshadow`

**Purpose**
- Fixture for simulated `/etc/gshadow`: group password/admin/member metadata paired with the `group` fixture.

**Important symbols / configuration**
- `gshadow` schema: `name:passwd:admins:members`.
- Most groups use `*` (locked/disabled group password).
- Password macros appear: `@PASS_DES test2@` (for `disk`) and `@PASS_DES test@` (for `nogroup`), indicating test-harness substitution to deterministic DES hashes.
- `crontab` and `Debian-exim` use `x` in password field (not `*`), intentionally distinct from other entries.

**Dependencies**
- Depends on harness preprocessing for `@PASS_DES ...@` tokens.
- Consumed with `group` by `chgpasswd`/libshadow parsers during password update checks.

**Integration role**
- Acts as expected shadow-side source of truth for group passwords while `group` provides structural group records.
- Supports scenarios around handling present/absent or mismatched shadow entries (as suggested by test directory naming).

**Risks / edge cases**
- Macro expansion failures would invalidate password assertions.
- Entry ordering differs from `group` near the tail (`nogroup` position), useful for verifying lookup-by-name rather than positional coupling.
- Test name implies a missing gshadow-entry scenario; this fixture alone appears largely complete, so the “missing entry” condition is likely introduced by test actions/input, not just static data.

**Study notes**
- Good file for studying how shadow tests encode expected hashes without hardcoding crypt output directly.

