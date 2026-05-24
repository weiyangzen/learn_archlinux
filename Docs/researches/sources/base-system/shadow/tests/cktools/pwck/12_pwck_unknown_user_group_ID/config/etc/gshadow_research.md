# Research: sources/base-system/shadow/tests/cktools/pwck/12_pwck_unknown_user_group_ID/config/etc/gshadow

Source group: `group-004971-c4b6fb8eeefb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/12_pwck_unknown_user_group_ID/config/etc/group`
- **Purpose:** Group database fixture for a `pwck` test case focused on ID consistency.
- **Important symbols/config:**
  - Standard `group` format: `name:passwd:gid:members`.
  - Most entries use `x` in passwd field, implying shadowed group passwords via `gshadow`.
  - Local test group `foo:x:1000:` exists.
  - `nogroup` uses sentinel GID `65534`.
- **Dependencies:** Must stay consistent with `gshadow` (same group names) and with `passwd` primary GIDs.
- **Integration role:** Provides the authoritative GID map that `pwck` uses when validating `passwd` account group references.
- **Risks/signals:** No group with GID `1001`; this is likely intentional to trigger an “unknown group ID” condition for a user in `passwd`.
- **Study notes:** This file looks Debian-like baseline + one custom fixture group (`foo`).

### `sources/base-system/shadow/tests/cktools/pwck/12_pwck_unknown_user_group_ID/config/etc/gshadow`
- **Purpose:** Shadow group database paired with `group` for consistency checks.
- **Important symbols/config:**
  - Format: `name:passwd:admins:members`.
  - Most passwd fields are `*` (disabled/no usable group password).
  - `crontab` and `Debian-exim` use `x`; `foo` is present as `foo:*::`.
- **Dependencies:** Should mirror group names from `etc/group`; tools may flag name-set mismatches between the two files.
- **Integration role:** Completes the group-account model so `pwck`/related checks can validate shadow/group alignment.
- **Risks/signals:** Mixed passwd markers (`*` vs `x`) are unusual but syntactically valid; main test focus is likely elsewhere (GID mapping).
- **Study notes:** Name coverage appears aligned with `group`, which helps isolate the intended failure to `passwd` GID resolution.

### `sources/base-system/shadow/tests/cktools/pwck/12_pwck_unknown_user_group_ID/config/etc/passwd`
- **Purpose:** User account fixture that drives the target inconsistency.
- **Important symbols/config:**
  - Format: `name:passwd:uid:gid:gecos:home:shell`.
  - User `foo` is `uid=1000`, `gid=1001`.
  - `foo` group in `etc/group` is GID `1000`, not `1001`.
- **Dependencies:** Usernames must match `shadow`; primary GIDs must exist in `group`.
- **Integration role:** Primary input for `pwck` user/group validation logic.
- **Risks/signals:** `foo` references non-existent primary group ID `1001`; this is the likely expected diagnostic for this test case.
- **Study notes:** The case is a clean single-point fault: user exists, shadow entry exists, but primary group mapping is broken.

### `sources/base-system/shadow/tests/cktools/pwck/12_pwck_unknown_user_group_ID/config/etc/shadow`
- **Purpose:** Password/aging companion for `passwd` entries.
- **Important symbols/config:**
  - Format: `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
  - Accounts in `passwd` all appear here, including `foo`.
  - `foo` has `!` (locked password), root has an MD5-style hash (`$1$...`).
- **Dependencies:** Username set must align with `passwd`; field structure must parse cleanly for `pwck`.
- **Integration role:** Keeps passwd/shadow relationship valid so the test isolates group-ID failure rather than missing shadow entries.
- **Risks/signals:** Little structural risk; locked `foo` password is not the targeted inconsistency.
- **Study notes:** This file appears intentionally consistent with `passwd`, reinforcing that the focal defect is unknown GID in `passwd`.

