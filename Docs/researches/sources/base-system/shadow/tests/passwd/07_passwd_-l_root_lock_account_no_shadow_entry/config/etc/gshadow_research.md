# Research: sources/base-system/shadow/tests/passwd/07_passwd_-l_root_lock_account_no_shadow_entry/config/etc/gshadow

Source group: `group-006854-a1095e48f9c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/passwd/07_passwd_-l_root_lock_account_no_shadow_entry/config/etc/group`
- **Purpose:** Fixture for group database state in this `shadow` test case; defines canonical system groups plus one test group (`foo`, GID 1000).
- **Important symbols/configuration:** Second field is `x` for all entries (group password indirection model), mostly empty member lists, standard low-numbered system GIDs, `nogroup` at `65534`.
- **Dependencies:** Must stay consistent with `/etc/gshadow` group names and with `/etc/passwd` primary GIDs (e.g., `root:0`, `foo:1000`).
- **Integration role:** Provides NSS/group resolution context so `passwd` operations run in a realistic account/group namespace.
- **Risks:** Name/GID drift vs `passwd`/`gshadow` can cause `grpck`/lookup failures and make test outcomes ambiguous.
- **Study notes:** `foo` is intentionally present as a non-system identity anchor for this fixture family.

## `sources/base-system/shadow/tests/passwd/07_passwd_-l_root_lock_account_no_shadow_entry/config/etc/gshadow`
- **Purpose:** Secure group metadata companion to `/etc/group` for the same fixture.
- **Important symbols/configuration:** Most group password fields are `*` (non-usable password), admin/member fields empty (`::`). `crontab` and `Debian-exim` use `x` in the password slot, which is notable/uncommon in mixed fixtures.
- **Dependencies:** Entry set should mirror `/etc/group` names; tools like `grpck`/group parsers expect coherent pair files.
- **Integration role:** Ensures group-shadow parsing paths are exercised while testing `passwd` behavior in a full account DB environment.
- **Risks:** Any missing/misaligned group entry vs `/etc/group` can trigger integrity checks or side effects unrelated to the target `passwd -l` scenario.
- **Study notes:** This file is mostly “locked/disabled group-password” semantics; no explicit group admins/members are modeled.

## `sources/base-system/shadow/tests/passwd/07_passwd_-l_root_lock_account_no_shadow_entry/config/etc/passwd`
- **Purpose:** Primary user account fixture for the test; includes root, service accounts, and test user `foo`.
- **Important symbols/configuration:**  
  - `root:x:0:0:...` uses shadow indirection (`x`).
  - `foo` stores a hash directly in `/etc/passwd` (`$1$...` MD5-crypt style) instead of `x`, and has shell `/bin/false`.
  - Service users mostly have non-login shells or restricted homes.
- **Dependencies:** UID/GID links into `/etc/group`; shadow-enabled accounts typically require matching entries in `/etc/shadow`.
- **Integration role:** Drives how `passwd` locates target account records and whether lock state changes happen in `passwd` vs `shadow` storage paths.
- **Risks:** Direct hash in `/etc/passwd` is intentionally legacy/insecure and can shift code-path behavior; fixture meaning depends on how test harness expects missing shadow entries.
- **Study notes:** `foo` having a passwd-hash while absent from `/etc/shadow` is likely the key anomaly to track when reading this test family.

## `sources/base-system/shadow/tests/passwd/07_passwd_-l_root_lock_account_no_shadow_entry/config/etc/shadow`
- **Purpose:** Secure password/aging fixture for accounts that use shadow storage.
- **Important symbols/configuration:**  
  - `root` has an MD5-crypt hash and aging fields (`min=0`, `max=99999`, `warn=7`).
  - Most system users use `*` (non-login via password).
  - `Debian-exim` uses `!` (locked password field).
  - No `foo` entry is present.
- **Dependencies:** Must align with `/etc/passwd` shadow-indirected users; absence/presence of entries determines `passwd` fallback/error behavior.
- **Integration role:** Central file for `passwd -l` lock mechanics when shadow is active; the test likely probes behavior around entry absence conditions.
- **Risks:** Apparent mismatch between test name (“root … no shadow entry”) and visible fixture content (root entry exists) suggests additional harness mutation/setup not shown here.
- **Study notes:** Focus follow-up on test driver/setup scripts to confirm which account is expected to lack shadow data at execution time.

