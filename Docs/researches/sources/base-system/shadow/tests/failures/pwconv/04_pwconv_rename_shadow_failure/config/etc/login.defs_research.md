# Research: sources/base-system/shadow/tests/failures/pwconv/04_pwconv_rename_shadow_failure/config/etc/login.defs

Source group: `group-005445-030d1b0fbfc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `pwconv` failure test case (`04_pwconv_rename_shadow_failure`), providing group names/GIDs that match the passwd/shadow dataset.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.), `shadow:x:42:`, `nogroup:x:65534:`, and test user group `foo:x:1000:`.
- **Dependencies:** Must stay name/GID-consistent with `passwd` primary GIDs and with `gshadow` group-name list.
- **Integration role:** Not directly rewritten by `pwconv`, but part of the full account database consistency expected by shadow-utils tests.
- **Risks:** Any group name/GID mismatch vs `passwd` or `gshadow` can create side-failures that mask the intended rename-failure scenario.
- **Study notes:** Debian-like fixture shape; empty member lists keep focus on identity mapping rather than membership logic.

### `config/etc/gshadow`
- **Purpose:** Secure group database companion to `group`, used to keep the test environment realistic for shadow/group tooling.
- **Important symbols/config:** One entry per group; mostly locked passwords (`*`), with `crontab:x::` and `Debian-exim:x::` as notable non-`*` values; `foo:*::` present.
- **Dependencies:** Group names must align 1:1 with `/etc/group`.
- **Integration role:** Primarily relevant to `grpconv` flows, but included so the fixture represents a coherent `/etc/{group,gshadow}` pair while testing `pwconv`.
- **Risks:** Drift between `group` and `gshadow` can trigger validation errors unrelated to the shadow rename failure.
- **Study notes:** Format is `group:passwd:admins:members`; admins/members empty throughout, minimizing confounders.

### `config/etc/login.defs`
- **Purpose:** Shadow-utils configuration file used by account tools; in `pwconv` context, it supplies aging defaults for newly created shadow entries.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`; also `UID_MIN 1000`, `GID_MIN 100`, path/env defaults, and many Debian PAM-related comments.
- **Dependencies:** Parsed by shadow-utils (`pwconv`, `useradd`, etc.); comment-heavy file tests parser tolerance for whitespace/comments/obsolete keys.
- **Integration role:** If `pwconv` must add missing `/etc/shadow` entries, these PASS_* values define aging fields.
- **Risks:** Misparsed/altered PASS_* values could change generated shadow aging fields and make test outcomes non-deterministic.
- **Study notes:** Most options here are incidental to this case; PASS_* is the key linkage to passwd↔shadow conversion behavior.

### `config/etc/passwd`
- **Purpose:** Primary account file input for `pwconv`; includes a deliberately non-shadowed password field for `foo`.
- **Important symbols/config:** Most users have `*` in field 2; `foo:abc:1000:1000::/nonexistent:/bin/sh` is the standout entry; `Debian-exim` shell is `/bin/false`.
- **Dependencies:** Username parity with `shadow`; primary GIDs should exist in `group`.
- **Integration role:** `pwconv` consumes this file, synchronizes/creates shadow records, and normally converts passwd password fields to `x` for shadowed accounts.
- **Risks:** Invalid/mismatched passwd entries can cause failures unrelated to rename handling; `foo`’s explicit `abc` is likely intentional to exercise update paths.
- **Study notes:** This fixture is designed to force meaningful passwd→shadow reconciliation instead of a no-op conversion.

### `config/etc/shadow`
- **Purpose:** Existing shadow database that `pwconv` will update during conversion; central to the rename-failure scenario.
- **Important symbols/config:** Full user coverage including `foo:!:12977:0:99999:7:::`; root has an MD5-style hash; aging fields mostly `0:99999:7`.
- **Dependencies:** Must track usernames in `passwd`; aging defaults align with `login.defs` PASS_* values.
- **Integration role:** `pwconv` edits and then commits shadow changes (typically via temp-file + rename pattern); this test targets failure in that commit step.
- **Risks:** If baseline shadow content is already inconsistent, test may fail before rename logic is reached, reducing signal quality.
- **Study notes:** `foo` mismatch (`passwd` has `abc`, shadow has `!`) is likely deliberate to ensure `pwconv` performs an actual shadow update before the forced rename failure.

