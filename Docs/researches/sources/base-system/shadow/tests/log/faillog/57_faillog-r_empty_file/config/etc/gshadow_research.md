# Research: sources/base-system/shadow/tests/log/faillog/57_faillog-r_empty_file/config/etc/gshadow

Source group: `group-006513-a0a96f6d6036`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/57_faillog-r_empty_file/config/etc/group)
- **Purpose:** Fixture group database for the `faillog` test scenario (`57_faillog-r_empty_file`), giving realistic system + local group topology.
- **Important symbols/config:** Classic `/etc/group` 4-field format (`name:passwd:GID:members`). Includes system groups (`root`, `daemon`, `shadow`, `nogroup`) and test users/groups (`foo` with GID `1000`, `users` containing `foo`).
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names/member/admin lists.
- **Integration role:** Provides group resolution context while the test exercises faillog behavior on an empty faillog file; helps ensure account/group parsing side effects do not break the case.
- **Risks:** Intentional inconsistencies vs `gshadow` (e.g., `tty`, `fax`, `cdrom`) could confuse debugging if one assumes strict sync; acceptable in tests but unsafe in real systems.
- **Study notes:** Verify how the harness validates group/gshadow consistency (or intentionally ignores it) in this test family.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/57_faillog-r_empty_file/config/etc/gshadow)
- **Purpose:** Shadowed group metadata fixture (secure companion to `/etc/group`) for the same faillog test environment.
- **Important symbols/config:** `/etc/gshadow` 4 fields (`group:passwd:admins:members`), mostly locked (`*`), with a few explicit admin/member entries (`adm`, `fax`, `cdrom`, `tty`).
- **Dependencies:** Name-level coupling to `/etc/group`; membership/admin semantics may be consumed by shadow utilities even when faillog is the primary command under test.
- **Integration role:** Ensures the sandboxed account DB looks like a full system so test execution paths that read NSS-style files do not fail due to missing gshadow.
- **Risks:** Divergence from `/etc/group` membership lists can produce non-obvious behavior if any helper command reconciles both sources.
- **Study notes:** Check whether this specific test ever calls tools that enforce or check group/gshadow parity.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/57_faillog-r_empty_file/config/etc/passwd)
- **Purpose:** User account fixture used by the test harness while exercising `faillog -r` with an empty faillog file.
- **Important symbols/config:** Standard 7-field passwd entries. Contains system users plus test principals `foo` (`UID/GID 1000`), `bar` (`1001`), `baz` (`1002`), and typical service accounts (`www-data`, `Debian-exim`, `nobody`).
- **Dependencies:** UID/GID and usernames must match `/etc/group` and `/etc/shadow`; shell/home fields may influence ancillary command behavior in tests.
- **Integration role:** Defines the candidate login names that faillog operations can target/reset, including both locked and normal-style accounts.
- **Risks:** Some users in passwd have special shells (`/bin/false`, `/bin/sync`) and empty GECOS fields; if scripts assume interactive users only, selection logic may drift.
- **Study notes:** Inspect the paired test script to see which usernames are passed to `faillog -r` and whether UID ranges are part of assertions.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/57_faillog-r_empty_file/config/etc/shadow)
- **Purpose:** Authentication shadow fixture paired with passwd for the faillog empty-file regression/behavior test.
- **Important symbols/config:** 9-field shadow entries with mixed password states: hashed root password, many locked service accounts (`*`), disabled users (`!`), and simple test values for `foo`/`baz` (`a`/`b`).
- **Dependencies:** Username must match `/etc/passwd`; password-state markers (`*`, `!`, hash/plain token) can affect how shadow tools classify accounts.
- **Integration role:** Allows test coverage across account states while focusing on faillog file handling; prevents missing-shadow failures in chrooted test runs.
- **Risks:** Non-production credential strings (`a`, `b`) are test-only and may trigger edge parsing paths; good for robustness, bad if reused outside fixtures.
- **Study notes:** Confirm whether assertions depend on account lock state or only on existence of passwd/shadow entries during `faillog -r` execution.

