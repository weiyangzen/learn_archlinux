# Research: sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config/etc/gshadow

Source group: `group-004745-5c5926824c2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a chrooted `useradd --root` test case; defines pre-existing groups and GIDs before mutation.
- **Important symbols/configuration:** Standard system groups (`root` GID 0 through service groups), `users:x:100:`, `nogroup:x:65534:`, plus `crontab` (101) and `Debian-exim` (102). Password field is `x` for all entries, implying companion secure group data in `gshadow`.
- **Dependencies:** Must stay consistent with `gshadow` group names; must align with `passwd` primary GIDs for existing accounts.
- **Integration role:** Acts as one of the authoritative identity databases read/written by shadow tools under chroot when creating users/groups.
- **Risks:** Name/GID drift vs `gshadow` or `passwd` can cause test failures or misleading behavior; sparse member lists may hide membership-related edge cases.
- **Study notes:** Useful for checking ID allocation behavior around low system GIDs, reserved `65534`, and package-style service groups.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture paired with `group` for the same chroot test.
- **Important symbols/configuration:** One entry per group; mostly `*` in password field (disabled/locked group passwords), with `crontab` and `Debian-exim` using `x`. Admin/member lists are empty (`::`).
- **Dependencies:** Must be entry-for-entry compatible with `/etc/group` names; shadow utilities expect synchronized group databases.
- **Integration role:** Provides the secure side of group state when `useradd`/group-management code touches group records under `--root`.
- **Risks:** Any missing or mismatched group entry vs `/etc/group` can trigger consistency errors; unusual `x` vs `*` mix may matter if tests assert exact file output.
- **Study notes:** Good file to inspect when analyzing how test harness validates group-password field preservation during account creation.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config/etc/passwd`
- **Purpose:** Baseline account database fixture for chrooted `useradd` tests.
- **Important symbols/configuration:** Contains root and system/service accounts only; no normal interactive user entries. Password field is `x` (delegated to `shadow`). Key anchors: `root` UID/GID 0, `nobody` 65534, `Debian-exim` 102 with `/bin/false`.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; usernames must match `/etc/shadow` entries.
- **Integration role:** Input state for UID/GID allocation and account existence checks when `useradd --root` runs.
- **Risks:** Inconsistent UID/GID/name mapping against `group`/`shadow` can invalidate test assumptions; limited user variety may not cover non-system-account edge cases.
- **Study notes:** Useful baseline for observing how `useradd` chooses new IDs and default shell/home behavior in a constrained fixture.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config/etc/shadow`
- **Purpose:** Secure password/aging fixture corresponding to `passwd` in the chroot test.
- **Important symbols/configuration:** `root` has an actual hash (`$1$...` MD5-crypt format), most system accounts are `*` (non-login), `Debian-exim` is `!` (locked). Aging fields are populated uniformly (`min=0`, `max=99999`, `warn=7`).
- **Dependencies:** Must match usernames in `/etc/passwd`; `passwd` `x` placeholders require this file for auth data.
- **Integration role:** Ensures `useradd` and related shadow code operate against realistic secure account metadata in `--root` mode.
- **Risks:** Any missing user row relative to `passwd` breaks account database integrity; weak/legacy hash format in fixtures can be confusing if mistaken for production guidance.
- **Study notes:** Good for understanding how tests distinguish unlocked, disabled, and locked account states via `hash`/`*`/`!` markers.

