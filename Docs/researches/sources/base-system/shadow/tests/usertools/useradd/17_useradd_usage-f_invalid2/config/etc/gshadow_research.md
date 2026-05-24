# Research: sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/gshadow

Source group: `group-007762-abfc60d0e568`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` negative-usage test (`-f invalid2`), providing canonical group namespace and GID map.
- **Important symbols/configuration:** Standard 4-field group format `name:passwd:GID:members`; includes system groups (`root`, `daemon`, etc.), regular buckets (`users`), and sentinel IDs like `nogroup:65534`.
- **Dependencies:** Must stay aligned with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/passwd ) primary GIDs and with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/gshadow ) group names.
- **Integration role:** Acts as one half of group database consistency during test setup; `useradd` reads/writes this when creating users/groups.
- **Risks:** Fixture realism can hide assumptions (Debian-like group set); accidental edits to GIDs can invalidate expected test outcomes.
- **Study notes:** Group member lists are empty, so test focus is likely argument validation and not supplementary membership mutation.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture for `/etc/group` in the same negative test case.
- **Important symbols/configuration:** 4-field gshadow format `name:passwd:admins:members`; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Name-for-name parity expected with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/group ); tooling may fail if entries diverge.
- **Integration role:** Ensures test environment covers shadow-group aware code paths, not just plain group file parsing.
- **Risks:** Inconsistent lock marker usage (`*` vs `x`) may be intentional but could confuse assumptions in stricter parsers.
- **Study notes:** No admins/members populated, reinforcing fixture intent as structural baseline rather than permission modeling.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/passwd`
- **Purpose:** Baseline account database for `useradd` usage-error test; defines existing users and UID/GID space.
- **Important symbols/configuration:** Standard 7-field passwd lines; includes root/system/service users plus `nobody` (`65534`) and `Debian-exim` (`102`), with mostly non-login shells.
- **Dependencies:** Primary GIDs must exist in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/group ); usernames must map to [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/shadow ).
- **Integration role:** Defines current account state that `useradd` should inspect before any add/modify logic.
- **Risks:** Hardcoded legacy service layout can make tests brittle if upstream defaults change.
- **Study notes:** No regular interactive users besides root; fixture is tailored to system-account-heavy scenarios.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/shadow`
- **Purpose:** Secure password-aging fixture aligned with `passwd` for the same test harness.
- **Important symbols/configuration:** 9-field shadow format; root has hashed password (`$1$...` MD5 style), many system users locked with `*`, `Debian-exim` locked with `!`; aging fields mostly `12977/12991:0:99999:7`.
- **Dependencies:** One-to-one username alignment with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/passwd ) is required for valid account resolution.
- **Integration role:** Enables `useradd`/shadow library behavior under a realistic password-aging context even when test target is CLI argument invalidity.
- **Risks:** Embedded real-looking hash and fixed aging epochs can trigger policy/tool warnings; also encodes legacy hash format.
- **Study notes:** The mix of `*` and `!` lock markers may be useful for testing parser/semantics tolerance beyond the immediate `-f` validation path.

