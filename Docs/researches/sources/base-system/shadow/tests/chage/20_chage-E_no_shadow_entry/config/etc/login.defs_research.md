# Research: sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/config/etc/login.defs

Source group: `group-004606-b494f15d675e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/config/etc/group`
- **Purpose:** Group database fixture for a `shadow`/`chage` test sandbox.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; GID alignment target for user `foo` in `passwd`.
- **Dependencies:** Must stay consistent with `gshadow` (same group names) and with `passwd` primary GIDs.
- **Integration role:** Provides NSS-style group context so the test exercises `chage` behavior in a realistic `/etc` set.
- **Risks:** Drift from `gshadow` or `passwd` can cause failures unrelated to `chage` logic (false positives/negatives).
- **Study notes:** Verify group/name parity with `gshadow`; confirm `foo` group/user IDs are intentionally `1000`.

### `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/config/etc/gshadow`
- **Purpose:** Shadowed group-password fixture paired with `group`.
- **Important symbols/config:** Mostly locked groups (`*`), with explicit `x` entries for `crontab` and `Debian-exim`, and `foo:*::`.
- **Dependencies:** One-to-one group name mapping with `/etc/group`.
- **Integration role:** Ensures tools reading secure group metadata do not fail while running the `chage` scenario.
- **Risks:** Name mismatch with `group` or malformed fields can break account-tool initialization before target behavior is tested.
- **Study notes:** Check field format `group:passwd:admins:members`; test does not appear to rely on membership lists here.

### `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/config/etc/login.defs`
- **Purpose:** Policy/config fixture for shadow utilities in the test environment.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, `DEFAULT_HOME yes`, path/env defaults.
- **Dependencies:** Parsed by shadow tools (`chage` family may consult defaults/policy behavior).
- **Integration role:** Stabilizes behavior across environments by pinning expected account-policy defaults.
- **Risks:** If policy values change, output or exit behavior in tests can shift even when core logic is unchanged.
- **Study notes:** For `chage -E` focus, expiry-date handling is primarily in `/etc/shadow`; `login.defs` is supporting context, not the main data source.

### `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/config/etc/passwd`
- **Purpose:** Primary account database fixture.
- **Important symbols/config:** Includes `foo:abc:1000:1000::/nonexistent:/bin/sh`; many system users; password placeholders in field 2.
- **Dependencies:** Usernames/GIDs should correspond with `group`; shadow-enabled semantics require matching entries in `shadow`.
- **Integration role:** Source of account existence/UID/GID/shell/home for the command under test.
- **Risks:** Presence of a passwd user without a corresponding shadow entry is likely the intentional edge case for this test; accidental edits can invalidate scenario intent.
- **Study notes:** Compare against `shadow` to identify the deliberate mismatch (notably `bin` exists here but is absent in `shadow`).

### `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/config/etc/shadow`
- **Purpose:** Secure password/aging database fixture; central file for `chage` expiration operations.
- **Important symbols/config:** Aging tuple format `lastchg:min:max:warn:inactive:expire:reserved`; `foo:!:12977:0:99999:7:::`; locked service accounts.
- **Dependencies:** Must map to users in `passwd`; mismatch is the key trigger for “no shadow entry” behavior.
- **Integration role:** Direct target for `chage -E` reads/writes and related error-path assertions.
- **Risks:** Missing/extra user rows determine whether test hits the intended failure path; malformed date fields can change parser behavior.
- **Study notes:** This fixture appears crafted so at least one passwd user lacks a shadow row, enabling negative-path validation for `chage` entry lookup.

