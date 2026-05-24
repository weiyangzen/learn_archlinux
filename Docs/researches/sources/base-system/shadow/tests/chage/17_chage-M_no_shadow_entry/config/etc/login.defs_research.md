# Research: sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/config/etc/login.defs

Source group: `group-004597-d7e4c6e7bc64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/config/etc/group`
- **Purpose:** Group database fixture for a `chage` regression scenario.
- **Important symbols/config:** Standard system groups plus test-local `foo:x:1000:`; `x` in password field indicates shadowed group passwords (paired with `gshadow`).
- **Dependencies:** Must align with `/etc/passwd` GIDs and `/etc/gshadow` group names.
- **Integration role:** Provides valid group resolution so the test can isolate `chage`/shadow-entry behavior instead of failing on group lookup.
- **Risks:** Any UID/GID drift against `passwd` can cause unrelated failures; fixture is Debian-shaped and may hide distro-specific behavior differences.
- **Study notes:** Check that `foo` primary group (`gid 1000`) exists here and in `passwd`.

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/config/etc/gshadow`
- **Purpose:** Shadow group database companion to `/etc/group`.
- **Important symbols/config:** Mostly `*` (locked/disabled group password usage), with `foo:*::`; `crontab` and `Debian-exim` use `x` (not the common locked marker), likely intentional fixture content.
- **Dependencies:** Name-level parity with `/etc/group`; utilities like `newgrp/gpasswd` read this format.
- **Integration role:** Keeps group-password layer present so `chage` test runs in a realistic shadow-enabled config tree.
- **Risks:** Nonstandard `x` entries may behave differently across implementations; not directly relevant to `chage` but can still create environment noise.
- **Study notes:** Treat as supporting fixture, not primary target of this test.

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/config/etc/login.defs`
- **Purpose:** Global shadow/login defaults fixture.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, plus logging/path/tty defaults.
- **Dependencies:** Parsed by shadow utilities and account-management tools; PAM comments indicate many settings are legacy/partially superseded.
- **Integration role:** Provides deterministic defaults in the test root, preventing host-environment leakage.
- **Risks:** Large legacy file can imply options that `chage` may ignore; future parser/semantic changes can subtly alter test outcomes.
- **Study notes:** For `chage -M`, per-user `/etc/shadow` fields are primary; `login.defs` is mostly baseline context.

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/config/etc/passwd`
- **Purpose:** Account database fixture with the users under test.
- **Important symbols/config:** Includes `foo:abc:1000:1000::/nonexistent:/bin/sh` and standard system users. Password field is not uniformly `x`; many are `*`, and `foo` has literal `abc`.
- **Dependencies:** Must map to `/etc/group` GIDs and (for shadow-enabled flows) `/etc/shadow` user entries.
- **Integration role:** Defines existence of users for `chage` operations.
- **Risks:** Mixed password-field styles can trigger behavior differences in strict parsers/policies.
- **Study notes:** Critical inconsistency for this testset: user `bin` exists here but has no matching entry in `/etc/shadow`.

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/config/etc/shadow`
- **Purpose:** Password-aging source of truth for `chage`.
- **Important symbols/config:** Aging tuple format is present; `foo:!:` is locked; many service accounts use `*`; `Debian-exim:!:` locked.
- **Dependencies:** Consumed directly by `chage`; must correspond to `/etc/passwd` usernames for normal operation.
- **Integration role:** Encodes the edge case under test: **missing shadow entry for an existing passwd user** (notably `bin`).
- **Risks:** This intentional mismatch can produce hard failures or specific error paths; fragile if test user selection changes.
- **Study notes:** This file is the core of `no_shadow_entry` behavior. Validate expected `chage -M` handling when passwd user exists but shadow record is absent.

