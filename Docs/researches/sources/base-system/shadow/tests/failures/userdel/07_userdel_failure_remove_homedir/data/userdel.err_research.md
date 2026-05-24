# Research: sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/data/userdel.err

Source group: `group-005551-273353e24956`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/data/group`
- **Purpose:** Static `/etc/group` fixture for a `userdel` failure-path test.
- **Important symbols/configuration:** Standard system groups with fixed GIDs; no `foo` group entry is present.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role:** Provides group database context while `userdel` attempts account cleanup.
- **Risks:** If group/gid mappings drift from sibling fixtures, test failures may reflect fixture inconsistency rather than `userdel` behavior.
- **Study notes:** Debian-like baseline (`nogroup`, `www-data`, `Debian-exim`) suggests portability assumptions are distro-flavored, not generic UNIX.

### FILE: `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/data/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture for group security metadata.
- **Important symbols/configuration:** Most group passwords are `*` (locked); `crontab` and `Debian-exim` use `x`; no explicit admins/members.
- **Dependencies:** Name alignment with `group` is required.
- **Integration role:** Ensures `userdel` runs with realistic group-shadow files present, even when failure is about home-dir removal.
- **Risks:** Subtle `*` vs `x` differences may affect parser branches in tooling that validates group credentials.
- **Study notes:** Empty member/admin fields keep focus away from supplemental group cleanup edge cases.

### FILE: `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/data/passwd`
- **Purpose:** `/etc/passwd` fixture used by the failure scenario.
- **Important symbols/configuration:** System users only; **no `foo` user entry**; shells and homes are typical service-account defaults.
- **Dependencies:** UID/GID pairs should match `group`; account names should match `shadow`.
- **Integration role:** Baseline identity DB loaded by test harness around `userdel`.
- **Risks:** Absence of `foo` in this snapshot vs `userdel.err` mentioning `foo` means this file is likely partial/pre-post state; misreading this can cause incorrect debugging assumptions.
- **Study notes:** `Debian-exim` uses `/bin/false`, reinforcing non-login service-account semantics.

### FILE: `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/data/shadow`
- **Purpose:** `/etc/shadow` fixture paired with `passwd`.
- **Important symbols/configuration:** Locked passwords (`*`) for system users, `!` for `Debian-exim`; aging fields mostly `12977:0:99999:7`.
- **Dependencies:** Entry names must mirror `passwd`.
- **Integration role:** Supplies authentication/aging metadata so account deletion path operates against realistic shadow data.
- **Risks:** Historical day-count values are synthetic and can confuse time-based reasoning if treated as real system state.
- **Study notes:** Again no `foo` entry, reinforcing that the error log likely captures runtime state not fully represented in this static snapshot.

### FILE: `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/data/userdel.err`
- **Purpose:** Expected stderr/output fixture for this negative test.
- **Important symbols/configuration:** Key failure lines:
  - mail spool missing: `/var/mail/foo`
  - directory removal failure marker: `rmdir FAILURE /home/foo`
  - final `userdel` error on `/home/foo`
- **Dependencies:** Coupled to test harness behavior that induces `rmdir` failure and captures stderr exactly.
- **Integration role:** Golden output asserting `userdel` reports both missing spool and home-directory removal failure.
- **Risks:** String-exact assertions are brittle across localization, wording, or upstream message changes.
- **Study notes:** This fixture is the clearest statement of test intent: verify robust error reporting when `-r` cleanup cannot remove home directory.

