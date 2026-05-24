# Research: sources/base-system/shadow/tests/su/11_su_sulog_failure/config/etc/login.defs

Source group: `group-006969-6a1b70f0ed4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/su/11_su_sulog_failure/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for `su`-related test execution.
- **Important symbols/config:** Standard system groups plus custom `myuser:x:424242:`; no `testsuite` group entry for GID `424243`.
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Provides group resolution context when `su` switches identity and initializes credentials.
- **Risks:** Missing group for `testsuite` GID can trigger edge behavior in tools expecting full passwd/group consistency.
- **Study notes:** Mostly Debian-like baseline; no supplemental members listed (empty member fields).

### FILE: `sources/base-system/shadow/tests/su/11_su_sulog_failure/config/etc/gshadow`
- **Purpose:** Shadowed group database fixture paired with `/etc/group`.
- **Important symbols/config:** Most entries use `*` (locked), some use `x` (`crontab`, `Debian-exim`, `myuser`); admin/member lists empty.
- **Dependencies:** Name alignment with `/etc/group` is required; consumers parse both files together.
- **Integration role:** Supports realistic NSS/group-shadow environment during `su` tests.
- **Risks:** Any drift vs `/etc/group` can cause lookup/parsing failures unrelated to target `sulog` behavior.
- **Study notes:** No `testsuite` entry here either, matching the incomplete account fixture pattern.

### FILE: `sources/base-system/shadow/tests/su/11_su_sulog_failure/config/etc/login.defs`
- **Purpose:** Core behavioral config for shadow tools; key driver for this test scenario.
- **Important symbols/config:**  
  - `SULOG_FILE /var/log/sulog`  
  - `SYSLOG_SU_ENAB no` (disables syslog path for `su`)  
  - `SYSLOG_SG_ENAB yes` (separate `sg/newgrp` behavior)  
- **Dependencies:** Parsed by shadow `su`; PAM may override many other auth/session knobs.
- **Integration role:** Forces `su` activity to depend on sulog file logging path, which is central to a `sulog_failure` test.
- **Risks:** Test can become environment-sensitive if PAM/build options bypass or alter `login.defs` effects.
- **Study notes:** File is largely Debian-default boilerplate; only a small subset is relevant to this case.

### FILE: `sources/base-system/shadow/tests/su/11_su_sulog_failure/config/etc/passwd`
- **Purpose:** User account fixture for identity targets and invoking users.
- **Important symbols/config:**  
  - `root` present with shell `/bin/bash`  
  - `myuser:x:424242:424242`  
  - `testsuite::424243:424243` (empty passwd field, custom UID/GID)  
- **Dependencies:** UID/GID linkage to `/etc/group`; password semantics tied to `/etc/shadow`.
- **Integration role:** Defines who can be switched to/from in `su` tests.
- **Risks:** `testsuite` has no matching `/etc/shadow` entry and no group entry in `/etc/group`, so behavior may vary by auth stack/policy.
- **Study notes:** Service/system users are included to mimic a realistic minimal distro account set.

### FILE: `sources/base-system/shadow/tests/su/11_su_sulog_failure/config/etc/shadow`
- **Purpose:** Password-aging and hash fixture for shadow-backed authentication.
- **Important symbols/config:**  
  - Hashes for `root` and `myuser` (MD5-style `$1$...`)  
  - Many system accounts locked with `*`  
  - `Debian-exim` locked with `!`
- **Dependencies:** Must correspond to users in `/etc/passwd`; missing entries affect auth flow.
- **Integration role:** Provides real password data for accounts relevant to `su` attempts.
- **Risks:** No `testsuite` entry despite `testsuite` in passwd may cause auth/path differences across PAM/shadow configurations.
- **Study notes:** Aging fields are permissive/default-like (`0:99999:7`), so this fixture emphasizes access/logging paths over expiry policy.

