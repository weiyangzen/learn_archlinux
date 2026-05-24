# Research: sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config/etc/login.defs

Source group: `group-006158-fab81601f772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` used by `groupdel` invalid-option scenario.
- **Important symbols/configuration:** Standard system groups plus a custom `foo:x:1000:` entry; `users` at GID `100`; `nogroup` at `65534`.
- **Dependencies:** Must stay consistent with `gshadow` group names; GID mappings interact with `/etc/passwd` primary GIDs.
- **Integration role:** Provides the authoritative group database that `groupdel` would parse; likely used to verify no modification occurs when CLI option parsing fails.
- **Risks:** `foo` has GID `1000`, which is referenced by user `bar` in `passwd`; accidental deletion or rewrite would create inconsistent account/group state.
- **Study notes:** Compare pre/post test file contents and inode/timestamp behavior to confirm failure happens before any write path.

### `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same test case.
- **Important symbols/configuration:** Mirrors group names from `group`; most entries use `*`; `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies:** Name alignment with `/etc/group` is required; `groupdel` updates must keep both files synchronized in normal flows.
- **Integration role:** Ensures test covers dual-file group metadata handling, not just plain `/etc/group`.
- **Risks:** Any mismatch with `/etc/group` can cause false failures unrelated to invalid-option behavior.
- **Study notes:** Validate exact entry parity with `group` during fixture audits.

### `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config/etc/login.defs`
- **Purpose:** Baseline Shadow suite configuration file included in the test root.
- **Important symbols/configuration:** `GID_MIN 100`, `GID_MAX 60000`, `SYSLOG_*`, `USERGROUPS_ENAB yes`, plus standard Debian-like defaults.
- **Dependencies:** Parsed by shadow utilities for policy defaults; may influence behavior in some group/user operations even if this specific invalid-option test exits early.
- **Integration role:** Provides realistic environment so command behavior matches normal shadow tool initialization paths.
- **Risks:** If parser behavior changes, unrelated config warnings/errors could mask the intended invalid-option assertion.
- **Study notes:** For this test, confirm whether `groupdel` reads `login.defs` before/after option validation.

### `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config/etc/passwd`
- **Purpose:** User account fixture paired with group data.
- **Important symbols/configuration:** Custom user `bar:x:1000:1000::/nonexistent:/bin/sh`; many system users; `Debian-exim` non-login shell.
- **Dependencies:** Primary GID `1000` for `bar` maps to group `foo` in `/etc/group`.
- **Integration role:** Lets tests detect group deletion safety constraints and unintended side effects on account-linked groups.
- **Risks:** Removing/changing `foo` would orphan `bar`’s primary GID mapping.
- **Study notes:** If invalid option handling is correct, `passwd` should remain byte-identical after test execution.

### `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config/etc/shadow`
- **Purpose:** Secure password-aging fixture for accounts in `passwd`.
- **Important symbols/configuration:** Mostly locked (`*`) system entries; `Debian-exim:!`; root has hashed password; consistent aging fields.
- **Dependencies:** Username alignment with `/etc/passwd` is required.
- **Integration role:** Completes realistic NSS/shadow account state for isolated test root, even if `groupdel` does not directly mutate this file.
- **Risks:** Drift from `passwd` usernames can introduce unrelated failures in tool startup/account checks.
- **Study notes:** This file is mainly environmental context in group-tool tests; watch for accidental rewrites during setup/teardown scripts.

