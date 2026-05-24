# Research: sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/gshadow

Source group: `group-005062-29c2d3c1319a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/group)
- **Purpose:** Test fixture for group database state in a `pwconv`-related error scenario.
- **Important symbols/config:** Mostly system groups with fixed low GIDs; `users:x:100:foo` includes `foo` as a member; `foo:$1$foogroupPassword:1000:` stores a hash-like value directly in `/etc/group` instead of `x`.
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and with `/etc/gshadow` group-name coverage.
- **Integration role:** Supplies group-side input to convtools test setup, including legacy/edge formatting patterns.
- **Risks/edge cases:** `foo` appears as a member/group but no `foo` user exists in `passwd`; `foo` group is absent in `gshadow`; direct hash-style password field can exercise conversion/sync edge paths.
- **Study notes:** Compare how tooling handles group entries that are present only in `group` and not mirrored in `gshadow`.

### FILE: [sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture for the same test scenario.
- **Important symbols/config:** Nearly all password fields are `*`; `crontab` and `Debian-exim` use `x`; admin/member fields are empty across entries.
- **Dependencies:** Should normally track group names from `/etc/group` one-for-one.
- **Integration role:** Lets test logic validate behavior when `group` and `gshadow` are not perfectly synchronized.
- **Risks/edge cases:** Missing `foo` entry despite `foo` existing in `/etc/group`; mixed marker values (`*` vs `x`) may trigger branchy parsing behavior.
- **Study notes:** Check whether the test expects strict consistency checks or tolerant merge/update behavior.

### FILE: [sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/passwd)
- **Purpose:** Primary account database fixture for conversion tooling.
- **Important symbols/config:** All accounts use `x` in password field; includes standard system users plus `Debian-exim`; no regular `foo` user.
- **Dependencies:** Username set should map to `/etc/shadow`; primary GIDs should resolve in `/etc/group`.
- **Integration role:** Source-of-truth user list for `pwconv` workflows, with realistic Debian-like service accounts.
- **Risks/edge cases:** Primary GID `65534` (`sync`, `nobody`) depends on `nogroup`; absence of `foo` user while `group` references `foo` introduces cross-file inconsistency.
- **Study notes:** Confirm whether test logic focuses on shadow file locking/error handling versus data-consistency anomalies.

### FILE: [sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config/etc/shadow)
- **Purpose:** Shadow password/aging fixture paired to `passwd`.
- **Important symbols/config:** One real hash for `root`; most service accounts use `*`; `Debian-exim` uses `!`; aging fields populated (`lastchg:min:max:warn` style values).
- **Dependencies:** Should correspond account-for-account with `/etc/passwd`.
- **Integration role:** Represents an already-shadowed system state used by convtools tests.
- **Risks/edge cases:** Mixed password markers (`$1$...`, `*`, `!`) force multiple credential-state code paths; if test simulates lock/error behavior, these states can confound diagnosis unless isolated.
- **Study notes:** Validate exact username parity with `passwd` first, then isolate whether failures stem from lock handling or credential-marker interpretation.

