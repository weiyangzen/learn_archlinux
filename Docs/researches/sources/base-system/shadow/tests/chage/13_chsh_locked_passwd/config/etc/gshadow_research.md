# Research: sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/gshadow

Source group: `group-004585-598e9ef9b770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/group`
- **Purpose:** Test fixture for local group database (`/etc/group`) used by this shadow test scenario.
- **Important configuration/symbols:**
  - Standard system groups with fixed low GIDs (`root`, `daemon`, `sudo`, etc.).
  - Custom group `myuser:x:424242:` defines GID `424242` for test users.
  - No explicit member lists in field 4 (empty trailing field across entries).
- **Dependencies:** Must align with GID references in [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/passwd).
- **Integration role:** Provides primary-group resolution for users under file-based NSS during test execution.
- **Risks/edge cases:**
  - If GID `424242` is missing or changed, `myuser*` primary group mapping breaks.
  - Empty supplementary-member lists can hide assumptions if test expects group membership via field 4.
- **Study notes:** This file is mostly baseline; the custom `myuser` group is the key test-specific part.

### `sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/gshadow`
- **Purpose:** Secure group database companion to `/etc/group`.
- **Important configuration/symbols:**
  - Most groups use `*` in password field (group password disabled/locked style).
  - `crontab`, `Debian-exim`, `myuser` use `x` in field 2 (not typical for gshadow in many real systems, likely fixture-driven).
  - Admin/member fields are empty for all groups.
- **Dependencies:** Must stay name-synchronized with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/group).
- **Integration role:** Lets shadow tools parse complete group security state without relying on host `/etc/gshadow`.
- **Risks/edge cases:**
  - Unusual `x` values may intentionally test parser tolerance/behavior differences.
  - Name drift vs `/etc/group` can cause lookup failures or inconsistent group handling.
- **Study notes:** Treat this as controlled parser input, not a production-style hardening example.

### `sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/passwd`
- **Purpose:** User account identity fixture (`/etc/passwd`) for system + custom users.
- **Important configuration/symbols:**
  - Test users `myuser1`..`myuser7` with UIDs `424242`..`424248`, all primary GID `424242`, shell `/bin/bash`.
  - `Debian-exim` uses `/bin/false` (non-login service style).
  - System users mostly point to `/bin/sh` with service home dirs.
- **Dependencies:**
  - Username and UID/GID mappings must match [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/shadow) and [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/group).
- **Integration role:** Supplies account metadata (UID/GID/shell/home) that `chage`/`chsh`-related tests operate on.
- **Risks/edge cases:**
  - `myuser*` names are valid here only if same names exist in `/etc/shadow`.
  - Shared primary GID across many users may mask per-user group assumptions.
- **Study notes:** The dense `myuser1..7` set suggests a matrix test where shadow aging state (not passwd fields) is the real variable.

### `sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/shadow`
- **Purpose:** Password/aging policy fixture (`/etc/shadow`) containing the core behavior-driving test data.
- **Important configuration/symbols:**
  - Field format used: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
  - System accounts mostly `*` (non-password login), `Debian-exim:!` (locked).
  - `myuser1..7` share same hash but vary aging/expiry fields to exercise boundary behavior:
    - `myuser2` differs in `lastchg/min/max/warn`.
    - `myuser3`/`myuser4` set explicit `expire` (`0`, `1`).
    - `myuser5`/`myuser6`/`myuser7` vary `inactive` (`0`/`1`) and expiration combinations.
  - Hashes use `$1$` (MD5 crypt), indicating old/weak algorithm but acceptable for deterministic fixtures.
- **Dependencies:** Must match usernames from [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config/etc/passwd).
- **Integration role:** Primary source for `chage` semantics in this test; likely where locked/expired account handling is validated.
- **Risks/edge cases:**
  - Small numeric differences (`expire`, `inactive`, `min`) can flip expected outcomes; fragile if edited casually.
  - Using absolute day counters (`12991`, etc.) may couple behavior to parser logic but not wall-clock date.
- **Study notes:** This is the highest-value file for understanding the test intent; `myuser1..7` form the effective scenario matrix.

