# Research: sources/base-system/shadow/tests/cktools/grpck/26_grpck_no_gshadow_file/config/etc/gshadow

Source group: `group-004908-90ee5774e3d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/26_grpck_no_gshadow_file/config/etc/group`
- **Purpose:** Test fixture for `grpck` group-database validation; provides canonical `/etc/group` entries plus a few intentional edge cases.
- **Important symbols/configuration:** Standard `name:passwd:GID:members` format. Notable lines: `users:x:100:foo`, `foo:x:1000:bar`, `Debian-exim:x:102:`.
- **Dependencies:** Cross-checked by `grpck` against `/etc/gshadow` and user existence in `/etc/passwd`.
- **Integration role:** Primary source of group definitions and membership lists for this test case.
- **Risks/signals:** `bar` appears as a member of group `foo` but is not present in provided `/etc/passwd` (likely intended inconsistency). Any group present here but absent in `gshadow` should trigger sync/consistency behavior depending on test mode.
- **Study notes:** Large baseline of Debian-like system groups suggests this fixture is meant to look realistic while injecting minimal anomalies.

### `sources/base-system/shadow/tests/cktools/grpck/26_grpck_no_gshadow_file/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture for `/etc/group`, used by `grpck` to validate group shadow consistency.
- **Important symbols/configuration:** `name:passwd:admins:members` format; mostly `*` in password/admin/member fields. `crontab:x::` differs from the common `*` pattern.
- **Dependencies:** Must align with `/etc/group` group names and often membership/admin semantics.
- **Integration role:** Secondary authority for group metadata in tests that exercise `grpck` consistency checks.
- **Risks/signals:** Several groups in `/etc/group` are missing here (for example `Debian-exim`), while `gshadow` includes `foo` and `users`. This mismatch is likely intentional test stimulus.
- **Study notes:** Directory name says “no_gshadow_file”, but this fixture includes `gshadow`; likely the harness manipulates presence/absence at runtime (inference from naming only).

### `sources/base-system/shadow/tests/cktools/grpck/26_grpck_no_gshadow_file/config/etc/passwd`
- **Purpose:** User-account fixture used to validate whether group members and primary GIDs are consistent.
- **Important symbols/configuration:** Standard `name:x:UID:GID:gecos:home:shell`. Includes system users plus `foo:x:1000:1000:::/bin/false`.
- **Dependencies:** Referenced indirectly by `/etc/group` member checks and by UID/GID relationship checks with `/etc/group`.
- **Integration role:** Provides account existence and primary-group mapping context for `grpck`.
- **Risks/signals:** `foo` exists and maps to GID `1000` (group `foo` exists), but listed member `bar` in `/etc/group` has no passwd entry.
- **Study notes:** Uses realistic legacy/system account set to avoid trivial test fixtures and improve behavior coverage.

### `sources/base-system/shadow/tests/cktools/grpck/26_grpck_no_gshadow_file/config/etc/shadow`
- **Purpose:** Password-aging/authentication companion for `/etc/passwd`; mainly completeness context for account database fixtures.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`. Most service accounts use `*`; `Debian-exim` and `foo` use `!` (locked); `root` has a real hash.
- **Dependencies:** Must track usernames in `/etc/passwd`; not directly a `grpck` primary input but part of coherent account dataset.
- **Integration role:** Ensures fixture resembles a full `/etc` account state, useful for broader check toolchains around shadow-utils tests.
- **Risks/signals:** If username sets diverge from `/etc/passwd`, unrelated failures can obscure group-check intent.
- **Study notes:** This file appears internally consistent with provided `/etc/passwd` usernames.

