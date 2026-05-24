# Research: sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/gshadow

Source group: `group-007702-97e8a7866515`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for the `useradd` invalid-option usage test, providing a realistic pre-existing group database.
- **Important symbols/config:** Standard `name:x:GID:members` format; mostly empty member lists; includes system groups (`root`, `daemon`, `shadow`) and regular ranges (`users:100`, `nogroup:65534`).
- **Dependencies:** Must align with `passwd` primary GIDs and `gshadow` group names; consumed by shadow-utils parsers during test setup.
- **Integration role:** Lets the test validate CLI error behavior without failures caused by missing/invalid group metadata.
- **Risks:** UID/GID assumptions are Debian-like and may be distro-specific; drift with paired fixtures (`gshadow`, `passwd`) can cause false negatives unrelated to option parsing.
- **Study notes:** Check one-to-one group-name coverage against `gshadow`; verify key GIDs used by fixture users exist here.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/gshadow)
- **Purpose:** Companion secure-group fixture for `/etc/group`, used so group shadow lookups succeed in the test environment.
- **Important symbols/config:** `name:passwd:admins:members`; most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Group names must match `/etc/group`; parser behavior depends on field count/order even when admin/member fields are empty.
- **Integration role:** Prevents test breakage from missing `gshadow` support paths when `useradd` touches group logic.
- **Risks:** Inconsistent password markers (`*` vs `x`) may encode historical distro policy; accidental name mismatch with `group` file can trigger unrelated failures.
- **Study notes:** Focus on schema validity and name parity, not semantics of each password marker, for this usage-error test.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/passwd)
- **Purpose:** Seed `/etc/passwd` account database to emulate a populated system before running `useradd` with invalid options.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; includes privileged/system accounts and `nobody`; shells vary (`/bin/sh`, `/bin/bash`, `/bin/false`).
- **Dependencies:** UID/GID and usernames should map to `/etc/group` and `/etc/shadow`; expected by shadow-utils and libc account resolution.
- **Integration role:** Ensures deterministic “existing account state” so usage-path assertions are not affected by empty-db edge cases.
- **Risks:** Hardcoded numeric IDs and account set may differ from non-Debian defaults; cross-file inconsistency could fail setup before argument validation logic is reached.
- **Study notes:** Verify every username has a shadow entry; verify each primary GID exists in `group`.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/shadow)
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd` for complete account metadata during test execution.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `*` marks locked accounts, `!` for `Debian-exim`, and `root` has an MD5-crypt hash (`$1$...`).
- **Dependencies:** Username parity with `/etc/passwd` is mandatory; field parsing behavior is part of shadow-utils code paths even for non-auth tests.
- **Integration role:** Keeps `useradd` from encountering missing shadow backend conditions while validating invalid-option usage output/exit behavior.
- **Risks:** Legacy hash format and static aging values are test artifacts but could be flagged by stricter policy tooling; accidental real-password reuse risk if fixtures are repurposed outside tests.
- **Study notes:** Confirm ordering and record count match `passwd`; treat hash content as fixture data, not security baseline.

