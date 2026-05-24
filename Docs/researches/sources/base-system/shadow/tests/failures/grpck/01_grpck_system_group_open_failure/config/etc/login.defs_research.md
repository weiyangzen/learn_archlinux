# Research: sources/base-system/shadow/tests/failures/grpck/01_grpck_system_group_open_failure/config/etc/login.defs

Source group: `group-005324-1d399acd0e9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Primary group database fixture for `grpck` in `01_grpck_system_group_open_failure`.
- **Important symbols/config:** Standard Debian-like system groups (`root`..`nogroup`), plus `crontab` (GID 101), `Debian-exim` (GID 102), and a non-system-style `foo` (GID 1000).
- **Dependencies:** Must align by group name with `config/etc/gshadow`; GIDs should map to primary/supplementary group usage in `config/etc/passwd`.
- **Integration role:** Serves as the file `grpck` validates/opens; central to this failure scenario.
- **Risks:** If this file is inaccessible in the test harness, `grpck` should fail early. Content itself is mostly well-formed, so failure is likely open/access-path driven rather than parse errors.
- **Study notes:** `foo:x:1000:` has no corresponding user in `passwd`, which is allowed but useful for checking whether the test is about open failure vs semantic mismatch handling.

## `config/etc/gshadow`
- **Purpose:** Shadow group database companion fixture for `grpck`.
- **Important symbols/config:** One entry per group name in `group`; mostly password marker `*`, with `crontab:x::` and `Debian-exim:x::`.
- **Dependencies:** Name-level synchronization with `config/etc/group` is required for consistency checks.
- **Integration role:** `grpck` may cross-check group/gshadow coherence; this file supports that path.
- **Risks:** Any missing/misaligned group name vs `group` would produce semantic diagnostics and could mask an intended “open failure” test.
- **Study notes:** Entry coverage appears complete for all listed groups, reducing confounding inconsistencies.

## `config/etc/login.defs`
- **Purpose:** Global shadow-suite defaults fixture; provides policy context for account/group tooling.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, logging and password-aging defaults, `USERGROUPS_ENAB yes`.
- **Dependencies:** Read by shadow utilities for default behavior; interacts indirectly with account/group operations.
- **Integration role:** Likely included as realistic environment config for test reproducibility, not the direct failure trigger.
- **Risks:** Policy values can affect tool behavior in some commands; if `grpck` path under test reads defaults, unexpected config changes could alter diagnostics.
- **Study notes:** File is Debian-style and heavily commented; active settings are conventional and should minimize unrelated behavior variance.

## `config/etc/passwd`
- **Purpose:** Account database fixture to pair with group data during consistency checks.
- **Important symbols/config:** System users plus `Debian-exim` UID/GID 102; no regular user with UID >=1000 besides none.
- **Dependencies:** Primary GIDs reference `group` entries (e.g., `games:60`, `man:12`, `nobody:65534`).
- **Integration role:** Enables cross-file validation paths where group ownership references are evaluated.
- **Risks:** Missing users for some groups is normal, but malformed UID/GID mappings would introduce additional test noise.
- **Study notes:** `foo` group in `group` has no matching `passwd` account; this is acceptable and useful to distinguish benign asymmetry from actual errors.

## `config/etc/shadow`
- **Purpose:** Secure password database fixture complementing `passwd`.
- **Important symbols/config:** Locked/service accounts mostly `*`; `Debian-exim:!`; root has hashed password and standard aging fields.
- **Dependencies:** Username set should match `passwd` usernames.
- **Integration role:** Mostly environmental realism for shadow toolchain tests; likely not central to a group-file open failure.
- **Risks:** Divergence from `passwd` username list could trigger unrelated integrity issues.
- **Study notes:** Username coverage appears aligned with `passwd`, helping keep this fixture focused on the intended `grpck` failure mode.

