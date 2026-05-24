# Research: sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/config/etc/gshadow

Source group: `group-005843-f3186637df94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `gpasswd -r` (remove group password) test scenario.
- **Important symbols/config:**
  - Standard group format: `name:passwd:GID:members`.
  - Most groups use `passwd` field `x`, indicating password data is expected in `/etc/gshadow`.
  - `users:x:100:foo` and `foo:x:1000:` are key custom entries tying user `foo` to supplementary group membership.
- **Dependencies:** Must stay consistent with `/etc/gshadow` (group password/admin/member state) and `/etc/passwd` (user/group IDs and membership names).
- **Integration role:** Primary file that `gpasswd` edits; this test likely validates behavior when shadow-group handling is unavailable/fallback is required.
- **Risks:** Any mismatch with `gshadow` or missing user/group references can make test outcomes ambiguous (failure due to fixture inconsistency vs real tool behavior).
- **Study notes:** Track exactly which group is targeted by the test harness and whether `x` is expected to remain, clear, or transform when `gshadow` is absent.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `/etc/group`; provides hidden group password/admin/member metadata.
- **Important symbols/config:**
  - Format: `name:passwd:admins:members`.
  - Most groups use `*` (typically no usable group password).
  - `users:*::foo` mirrors membership from `/etc/group`.
  - `crontab:x::` and `Debian-exim:x::` stand out as non-`*` password-field values, likely intentional edge data.
- **Dependencies:** Must mirror group names and memberships in `/etc/group`; consumed by `gpasswd` when shadow-group support is active.
- **Integration role:** In a `no_gshadow_file` test, this file is likely present in fixture setup but removed/ignored during execution to test fallback logic.
- **Risks:** If this file is accidentally used when test expects it missing, assertions may validate the wrong code path.
- **Study notes:** Confirm harness lifecycle: whether `config/etc/gshadow` is deleted before command run or excluded at install time.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/config/etc/passwd`
- **Purpose:** User account fixture enabling name/UID/GID resolution for group-tool operations.
- **Important symbols/config:**
  - Format: `name:x:UID:GID:GECOS:home:shell`.
  - Includes system accounts plus test user `foo:x:1000:1000:::/bin/false`.
  - `foo` aligns with group file entries (`foo` group and membership in `users`).
- **Dependencies:** Must be coherent with `/etc/group` and `/etc/shadow` for user existence and primary-group mapping.
- **Integration role:** Provides identity context so `gpasswd` and related checks can validate members/admins against real users.
- **Risks:** Missing or renamed `foo` would invalidate group membership semantics and can cause false-negative test failures.
- **Study notes:** Verify whether the test interacts only with groups or also checks user validation paths.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture backing `/etc/passwd`; needed for realistic account database state.
- **Important symbols/config:**
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; many system users use `*`; `Debian-exim` and `foo` use `!` (locked).
  - Aging values are fixed historical integers (`12977`, `12991`) typical for deterministic fixtures.
- **Dependencies:** Username alignment with `/etc/passwd` is required; not directly edited by `gpasswd` but part of complete NSS-style fixture state.
- **Integration role:** Stabilizes account backend so failures are attributable to group-password logic, not missing auth metadata.
- **Risks:** Strict validation changes in tooling could make old/static aging values unexpectedly relevant.
- **Study notes:** Treat as supporting fixture; only investigate deeply if test failures mention account lookup or shadow parsing paths.

