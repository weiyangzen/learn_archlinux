# Research: sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/login.defs

Source group: `group-005565-26ce1afe42ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/group`
- **Purpose:** Baseline `/etc/group` database for a `userdel` failure-path test fixture.
- **Important symbols/config:** Includes standard system groups plus `foo:x:1000:` (the target user’s primary group) and `nogroup:x:65534:`.
- **Dependencies:** Must stay name/GID-consistent with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/passwd) and [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/gshadow).
- **Integration role:** `userdel` reads/writes this file when removing user references and possibly deleting user private groups.
- **Risks:** Any mismatch with `gshadow` group names or with `foo` GID can turn this into a different failure mode than the intended `open_gshadow` path.
- **Study notes:** Fixture is minimal but complete enough for account/group cross-checks during deletion logic.

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/gshadow`
- **Purpose:** Shadow-group companion database used to exercise failure behavior around gshadow handling.
- **Important symbols/config:** Contains entries for all groups, including `foo:!::`; most system groups use `*`, while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** One-to-one group-name alignment with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/group).
- **Integration role:** Central to this test case name (`userdel_open_gshadow_failure`): `userdel` should attempt to open/process this file and handle failure correctly.
- **Risks:** `x` in gshadow password fields is atypical and could affect parser/validation expectations if code assumes only `!/*/hash`.
- **Study notes:** This file is likely the direct fault target; actual failure trigger (permissions, missing file, injected errno) is outside this snippet.

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/login.defs`
- **Purpose:** Provides policy defaults consumed by shadow utilities during user management in test environment.
- **Important symbols/config:** `MAIL_DIR /var/mail`, `USERGROUPS_ENAB yes`, `UID_MIN 1000`, `GID_MIN 100`, plus standard login/password aging defaults.
- **Dependencies:** Read by `userdel` and related tools for behavior toggles; interacts indirectly with account/group files.
- **Integration role:** Ensures deterministic behavior in test runs, especially around user-group handling (`USERGROUPS_ENAB`).
- **Risks:** If parser behavior changes or unsupported keys warn/fail differently, tests may become brittle even when gshadow logic is unchanged.
- **Study notes:** Most settings are legacy/default-heavy; only a few keys are likely relevant to this specific `userdel` scenario.

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/passwd`
- **Purpose:** Baseline user database for the failure test.
- **Important symbols/config:** Includes `foo:x:1000:1000:foo:/home/foo:/bin/sh` as deletion target and typical system/service accounts.
- **Dependencies:** `foo` links to group `foo` (GID 1000) in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/group); entries correspond to [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/shadow).
- **Integration role:** Primary source `userdel` updates/removes; drives lookup of target UID/GID and home shell metadata.
- **Risks:** If `foo` were absent or inconsistent, test would fail for “user not found” rather than gshadow-open handling.
- **Study notes:** `nobody` uses GID 65534, mapped to `nogroup` in group file, so baseline consistency is preserved.

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/shadow`
- **Purpose:** Password-aging/auth backend paired with `passwd` entries.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` indicate locked passwords; all accounts include aging fields.
- **Dependencies:** Username one-to-one mapping with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/passwd).
- **Integration role:** `userdel` must remove target entries consistently across passwd/shadow even when gshadow path errors occur.
- **Risks:** Divergence from passwd usernames can cause alternate error paths and mask the intended gshadow-open failure behavior.
- **Study notes:** File appears intentionally normal; the focal negative condition is likely not here but in gshadow access semantics.

