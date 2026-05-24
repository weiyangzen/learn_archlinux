# Research: sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/gshadow

Source group: `group-007459-e79cd6a2ad78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/group`
- **Purpose:** Fixture `/etc/group` state for `usermod -u 100 fooinvalid` negative test.
- **Important symbols/configuration:** Contains many system groups plus test principals `foo:x:1000:` and `foo2:x:1001:`; `foo` is listed as supplementary member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must stay name-aligned with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/passwd ) and group-name aligned with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/gshadow ).
- **Integration role:** After expected failure (status `6`), harness diffs this file against live `/etc/group` to prove `usermod` made no modifications.
- **Risks / study notes:** There are cross-file membership mismatches vs `gshadow` (for example `tty`, `users`), so this fixture is not a strict consistency model; it is mainly a “must remain unchanged” oracle for this scenario.

### FILE: `sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same invalid-user path.
- **Important symbols/configuration:** Format is `group:passwd:admins:members`; mostly `*` locked group passwords; includes explicit member/admin examples (`adm`, `fax`, `cdrom`, `floppy`); has `foo` and `foo2` group entries.
- **Dependencies:** Must track group names present in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/group ).
- **Integration role:** Test compares it post-run to ensure failing `usermod` does not touch `/etc/gshadow` or acquire side-effect writes.
- **Risks / study notes:** Some entries use `x` instead of `*` (`crontab`, `Debian-exim`) and membership differs from `group`; useful reminder that this test is about immutability on failure, not semantic normalization.

### FILE: `sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/passwd`
- **Purpose:** Primary account database fixture controlling user existence lookup.
- **Important symbols/configuration:** Contains valid users including `foo` (`uid/gid 1000`) and `foo2` (`1001`), but **no `fooinvalid` entry**; many service/system accounts included.
- **Dependencies:** Must correspond to [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/shadow ) usernames and to group IDs defined in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/group ).
- **Integration role:** Missing `fooinvalid` is the direct trigger for expected stderr `usermod: user 'fooinvalid' does not exist` and exit code `6`; file is then asserted unchanged.
- **Risks / study notes:** If `fooinvalid` were added here accidentally, this test would stop validating the intended error path and could mutate state.

### FILE: `sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `passwd` for account metadata integrity checks.
- **Important symbols/configuration:** Has entries for all listed users, including `foo` and `foo2` with `!` (locked) password fields; no `fooinvalid` entry.
- **Dependencies:** Username set must match [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/passwd ).
- **Integration role:** Harness diffs `/etc/shadow` after the failed operation to ensure invalid-target `usermod` does not write shadow data.
- **Risks / study notes:** Since the test compares exact file content, even benign automatic aging/format changes would fail it; this makes it sensitive and good at detecting unintended writes.

