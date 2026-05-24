# Research: sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/config/etc/gshadow

Source group: `group-006382-4acde9a6539f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/config/etc/group`
- **Purpose:** Test fixture for `/etc/group`; defines group names, numeric GIDs, and supplementary members used by account tools.
- **Important symbols/config:** Standard `name:x:GID:members` format; many low-ID system groups plus local groups `users` (GID 100) and `foo` (GID 1000). User `foo` is intentionally present in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must align with usernames from `passwd` and group metadata in `gshadow`; consumers include libc/NSS and shadow-utils consistency tooling.
- **Integration role:** Provides group context for the `faillog` test scenario, especially around account lifecycle edge cases (removed/stale users vs persisted records).
- **Risks:** Potential cross-file drift with `gshadow` membership/admin fields; stale member lists can survive user removal and create ambiguous behavior in account-check utilities.
- **Study notes:** Check whether this test expects strict `group`/`gshadow` parity or deliberately tolerates inconsistencies.

## FILE: `sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/config/etc/gshadow`
- **Purpose:** Secure group database fixture (`/etc/gshadow`) for group passwords/admin/member lists.
- **Important symbols/config:** Predominantly `*` in password field (non-usable group password), with `x` for some entries (`crontab`, `Debian-exim`). Entries like `fax:*:foo:foo` and `cdrom:*:foo:foo` exercise admin/member handling.
- **Dependencies:** Mirrors group names from `/etc/group`; semantic consistency is expected by tools such as `grpck`/`gpasswd`.
- **Integration role:** Complements `/etc/group` so tests can cover behavior when auxiliary account databases are present during login-failure/account-removal workflows.
- **Risks:** Several memberships differ from `/etc/group` (e.g., `tty`, `users`, `floppy`), which may be intentional but can mask whether failures come from `faillog` logic or DB inconsistency.
- **Study notes:** Treat as a realism/robustness fixture; verify if the test harness validates or ignores `gshadow` drift.

## FILE: `sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/config/etc/passwd`
- **Purpose:** Core account fixture (`/etc/passwd`) defining login names, UID/GID mapping, homes, and shells.
- **Important symbols/config:** Mix of system accounts and test users `foo` (UID 1000), `bar` (1001), `baz` (1002). `Debian-exim` uses `/bin/false`; most others use `/bin/sh`.
- **Dependencies:** Usernames must match `/etc/shadow`; primary GIDs should exist in `/etc/group` (notably, GIDs 1001/1002 for `bar`/`baz` are not defined here).
- **Integration role:** Likely primary enumeration source for `faillog -a` behavior in this test case (who is considered an existing user).
- **Risks:** Missing primary group definitions for some users can trigger edge behavior in account/group checks; may be deliberate to stress robustness.
- **Study notes:** Focus on UID continuity and presence/absence of users when interpreting “removed user” semantics in related faillog state.

## FILE: `sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/config/etc/shadow`
- **Purpose:** Authentication/aging fixture (`/etc/shadow`) paired with `passwd` entries.
- **Important symbols/config:** Root has hashed password; many system users use `*` (non-login); `bar` and `Debian-exim` use `!` (locked); `foo`/`baz` have simple placeholder passwords (`a`, `b`) for deterministic tests.
- **Dependencies:** One-to-one username mapping with `/etc/passwd` is required; consumed by PAM/login/shadow-utils paths that may generate faillog records.
- **Integration role:** Enables test-controlled authentication outcomes (valid, locked, disabled) while exercising faillog reporting/cleanup paths.
- **Risks:** Weak/plain placeholder passwords are unsafe outside isolated tests; mixed lock markers (`*` vs `!`) can affect interpretation of “disabled” vs “locked” states.
- **Study notes:** Aging fields are largely uniform (`12977:0:99999:7`), suggesting deterministic baseline rather than policy coverage.

