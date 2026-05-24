# Research: sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/gshadow

Source group: `group-006569-1f557f133770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` in `shadow`’s `lastlog` test environment; defines group namespace, GIDs, and supplementary membership.
- **Important symbols/config:**
  - Format: `group_name:passwd_field:gid:members`.
  - Mix of system groups (`root`, `daemon`, `www-data`, `nogroup`) and local group `foo` (`gid 1000`).
  - `foo` is deliberately present in several supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`) to exercise membership handling.
- **Dependencies:** Must be interpreted alongside [gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/gshadow) and user primary GIDs in [passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/passwd).
- **Integration role:** Provides group resolution context for account-related tooling in the test rootfs; supports realistic NSS-style flat-file lookups.
- **Risks:** Fixture contains non-minimal, partially inconsistent membership vs `gshadow` (likely intentional), which can confuse assumptions if reused outside this test.
- **Study notes:** Check whether tests expect strict `group`/`gshadow` synchronization or only tolerate parsing and lookup.

### `sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture (`/etc/gshadow`) for group admins/members and shadowed group passwords.
- **Important symbols/config:**
  - Format: `group_name:passwd_field:admins:members`.
  - Most groups use `*` (no usable group password).
  - Some entries use `x` (`crontab`, `Debian-exim`), indicating presence semantics differing from the common `*` pattern.
  - Extra admin/member assignments appear (`fax`, `cdrom`, `tty`) and do not always mirror `group`.
- **Dependencies:** Must align by group name with [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/group); consumed by shadow-utils group management code paths.
- **Integration role:** Enables tests to cover behavior when both `group` and `gshadow` exist, including mismatch tolerance.
- **Risks:** Divergent entries vs `group` can produce ambiguous “source of truth” behavior depending on utility/function path.
- **Study notes:** Useful fixture for validating merge/sync logic and error handling in group tooling.

### `sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/passwd`
- **Purpose:** User account fixture (`/etc/passwd`) used by `lastlog` tests to enumerate accounts and user metadata.
- **Important symbols/config:**
  - Format: `user:passwd_field:uid:gid:gecos:home:shell`.
  - Includes root/system accounts plus local users `foo` (1000), `bar` (1001), `baz` (1002).
  - Shell mix includes `/bin/bash`, `/bin/sh`, `/bin/false`, `/bin/sync`.
  - Primary GIDs `1001`/`1002` (for `bar`/`baz`) are not present in `group`, likely intentional to test robustness with incomplete group DB.
- **Dependencies:** Mapped to authentication state in [shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/shadow); group relations from [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/group).
- **Integration role:** Primary account list that `lastlog`-style utilities iterate over when reporting last login records.
- **Risks:** Inconsistent group backing and mixed login shells can alter behavior across tools if tests assume stricter account validity.
- **Study notes:** Distinguish “enumerable user” from “login-capable user”; `lastlog` often keys on presence in passwd, not successful login eligibility.

### `sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/shadow`
- **Purpose:** Password-aging/auth state fixture (`/etc/shadow`) for accounts defined in `passwd`.
- **Important symbols/config:**
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual MD5-hash style value (`$1$...`), while most system users are `*` (non-login), and several users are `!` (locked).
  - Shared aging values (`12977`/`12991`, `0:99999:7`) create controlled, stable test conditions.
- **Dependencies:** Name-keyed against [passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config/etc/passwd); interpreted by shadow-utils auth/account logic.
- **Integration role:** Lets tests cover account states (active hash vs locked vs disabled) without external auth backends.
- **Risks:** Historic hash format/date values are test-only; unsafe to treat as modern policy guidance.
- **Study notes:** For `lastlog`, shadow state may not block listing but can influence related tools/filters in shared code paths.

