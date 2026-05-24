# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/gshadow

Source group: `group-007651-d9683e1beb6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for the `chpasswd-PAM` test case; defines system groups and GIDs used during account/password operations.
- **Important symbols/config:** Standard `name:x:GID:members` format; mostly classic Debian-like system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`), with empty member lists.
- **Dependencies:** Parsed alongside [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/gshadow) and identity files (`passwd`/`shadow`) by libc/NSS and shadow utilities.
- **Integration role:** Provides deterministic group namespace so `chpasswd`/PAM behavior is tested without host-group variance.
- **Risks:** Hard-coded UID/GID-era assumptions can become brittle if tests implicitly depend on modern distro defaults.
- **Study notes:** Check one-to-one group-name alignment with `gshadow`; membership fields are intentionally empty, so group-membership side effects are not under test here.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/gshadow)
- **Purpose:** Shadowed group credential fixture corresponding to `group`.
- **Important symbols/config:** `name:passwd:admins:members` entries are mostly `*` (locked/no group password). `crontab` and `Debian-exim` use `x` in password field.
- **Dependencies:** Must stay name-synchronized with `group`; consumed by shadow/group-management tooling in test environment.
- **Integration role:** Ensures group shadow metadata exists and is parseable while password update behavior is exercised elsewhere.
- **Risks:** Mixed `*` vs `x` conventions can be semantically sensitive across tools; malformed sync with `group` would create parsing/auth edge failures unrelated to target test.
- **Study notes:** Verify every group in `group` appears here; this fixture appears complete for listed names.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/passwd)
- **Purpose:** Core account database fixture for the case named `1st_invalid_passwd_entry`.
- **Important symbols/config:** Standard `name:passwd:UID:GID:GECOS:home:shell`; most entries use `x` (shadow-indirect), but `nobody:foo:...` is intentionally nonstandard and likely the “invalid passwd entry” trigger.
- **Dependencies:** Cross-checked against `shadow` for account/password-source semantics; consumed directly by `chpasswd` and PAM/NSS account lookup paths.
- **Integration role:** Drives the negative-path condition under test while keeping other system users stable.
- **Risks:** The explicit `foo` password field may trigger behavior differences depending on strictness in parsing/validation and whether shadow fallback is expected.
- **Study notes:** Confirm username coverage against `shadow` (all passwd users are present there). `Debian-exim` has `/bin/false`, consistent with service-account intent.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/shadow)
- **Purpose:** Password-hash and aging fixture paired with `passwd`.
- **Important symbols/config:** Root has an MD5-style hash (`$1$...`); most service accounts are `*` locked; `Debian-exim` is `!` locked. Aging fields use `12977/12991`, `0`, `99999`, `7`.
- **Dependencies:** Must align with `passwd` usernames; interpreted by shadow library/utilities during password updates and policy checks.
- **Integration role:** Establishes expected shadow-auth context so test can isolate handling of the invalid `passwd` entry.
- **Risks:** MD5 hash format may be unsupported or policy-rejected in stricter modern crypto configurations, potentially affecting portability if hash verification is exercised.
- **Study notes:** Case name mentions “no shadow file” but this fixture includes one; likely test harness manipulates presence/usage at runtime. Validate actual test script flow before drawing conclusions.

