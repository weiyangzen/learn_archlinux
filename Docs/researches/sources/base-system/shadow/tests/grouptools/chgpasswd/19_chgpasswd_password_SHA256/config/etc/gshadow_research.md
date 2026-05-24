# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/19_chgpasswd_password_SHA256/config/etc/gshadow

Source group: `group-005708-8208a6be9daf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline Unix group database fixture for `chgpasswd` test case `19_chgpasswd_password_SHA256`; provides stable GID/name mapping and group membership state.
- **Important symbols/config:** Classic `name:passwd:GID:members` format; nearly all entries use `x` in password field (password data delegated to `gshadow`); includes system groups (`root`, `daemon`, `shadow`) and Debian-style service groups (`www-data`, `Debian-exim`).
- **Dependencies:** Must stay consistent with `gshadow` by group name; indirectly aligned with `passwd` primary GIDs.
- **Integration role:** Input dataset loaded by shadow-utils test harness before running `chgpasswd`; used to verify group identity resolution and non-target group stability.
- **Risks:** Any name/GID drift versus `gshadow`/`passwd` can cause parser failures or false negatives; editing member lists could change expected side effects.
- **Study notes:** This file carries identity structure, not secret material; password-hash assertions should be expected in `gshadow`, not here.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture where group passwords/admin/member metadata live; key file for testing `chgpasswd` behavior.
- **Important symbols/config:** `name:passwd:admins:members`; most passwords are `*` (locked/no usable password), while `crontab` and `Debian-exim` use `x` placeholders in this fixture.
- **Dependencies:** Must match `group` entries 1:1 by group name; consumed by `chgpasswd`/`newgrp` logic in shadow-utils.
- **Integration role:** Primary mutation target for group password updates (including hash algorithm selection such as SHA-256 in this test family).
- **Risks:** Placeholder semantics (`*`, `x`, `!`) differ across tools/policies; accidental mismatch with expected fixture state can invalidate algorithm-specific assertions.
- **Study notes:** For a SHA-256 test, verify resulting hash prefix expectations in this file after test execution (typically `$5$` for SHA-256).

### `config/etc/passwd`
- **Purpose:** User account fixture providing UID/GID/home/shell context so group/shadow tools run against a realistic account set.
- **Important symbols/config:** Standard `name:x:UID:GID:GECOS:home:shell`; password field is `x` (delegated to `shadow`); mostly system/service users plus `root` and `nobody`.
- **Dependencies:** Primary GIDs should exist in `group`; usernames should align with `shadow`.
- **Integration role:** Supports account/group resolution during test execution even though `chgpasswd` focuses on group passwords.
- **Risks:** UID/GID inconsistencies or missing companion entries in `shadow` can break setup or produce unrelated test failures.
- **Study notes:** This dataset is intentionally minimal and service-heavy; no regular interactive users besides `root`.

### `config/etc/shadow`
- **Purpose:** Secure user password-aging fixture; mostly contextual for this group-password test but required for coherent `/etc` account state.
- **Important symbols/config:** `root` has hashed password (`$1$...`, MD5-style prefix), many system users are `*` (disabled), `Debian-exim` is `!` (locked), with aging fields populated.
- **Dependencies:** Must map 1:1 with `passwd` usernames; parsed by shadow-utils account code paths.
- **Integration role:** Likely non-target in this specific `chgpasswd` scenario; provides realistic authentication metadata so only intended files change.
- **Risks:** Test name says SHA256, but this file contains MD5 for `root`; that is not necessarily wrong, but can confuse reviewers if they assume this file is under test.
- **Study notes:** Distinguish user-password hashing (`shadow`) from group-password hashing (`gshadow`) when reading results; algorithm assertions for `chgpasswd` should usually be anchored to `gshadow`.

