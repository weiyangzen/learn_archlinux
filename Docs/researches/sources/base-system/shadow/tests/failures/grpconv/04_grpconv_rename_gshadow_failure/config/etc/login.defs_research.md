# Research: sources/base-system/shadow/tests/failures/grpconv/04_grpconv_rename_gshadow_failure/config/etc/login.defs

Source group: `group-005357-8026f167b236`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary group database fixture for a `grpconv` failure test (`rename gshadow failure` case).
- **Important symbols/config:** Standard Debian-like system groups plus `foo:x:1000:`; uses `x` in password field to indicate shadowed group passwords.
- **Dependencies:** Must stay aligned with `config/etc/gshadow` entries and with `passwd` primary GIDs for account consistency.
- **Integration role:** Input state that `grpconv` reads while generating/updating `gshadow` and performing file replacement/rename steps.
- **Risks:** Any entry mismatch with `gshadow` can change failure mode from rename-path failure to data-validation failure; test sensitivity to ordering/content drift.
- **Study notes:** Group names are near 1:1 with `gshadow`, suggesting the test targets filesystem/atomic-update behavior rather than schema conversion.

### `config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `group` for the same failure scenario.
- **Important symbols/config:** Mostly `*` locked group passwords; `crontab:x::` and `Debian-exim:x::` stand out as non-`*` values; includes `foo:*::`.
- **Dependencies:** Must correspond to `group` by group name; consumed by `grpconv` update logic and temp-file/rename workflow.
- **Integration role:** Existing target file likely involved in the rename-failure path (e.g., replacement of `gshadow` after rewrite).
- **Risks:** If pre-state diverges too much from `group`, test could fail for semantic sync issues before hitting rename failure.
- **Study notes:** Presence of preexisting valid `gshadow` indicates this is not a first-time conversion case.

### `config/etc/login.defs`
- **Purpose:** Global shadow-suite configuration fixture included for realistic command environment.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `SYSLOG_*_ENAB`, password aging defaults, `USERGROUPS_ENAB yes`; many options marked PAM-obsoleted.
- **Dependencies:** Parsed by shadow tools for policy defaults; indirectly affects behavior/logging rather than core rename mechanics.
- **Integration role:** Environmental config baseline so test runs with deterministic policy values.
- **Risks:** Changes in defaults (especially IDs/policy toggles) may alter tool code paths and make failure reproduction less stable.
- **Study notes:** Mostly boilerplate Debian-style file; likely not the focal trigger for this specific failure case.

### `config/etc/passwd`
- **Purpose:** Account database fixture to provide full NSS-style system context during test execution.
- **Important symbols/config:** System users plus `foo:abc:1000:1000::/nonexistent:/bin/sh`; primary GIDs map into `group`.
- **Dependencies:** Coupled with `shadow` by username and with `group` by GID.
- **Integration role:** Ensures shadow tools see coherent user/group universe while running conversion utilities.
- **Risks:** `foo` has inline password token (`abc`) while `shadow` has `!`; intentional inconsistency may affect auth semantics if unrelated tools are invoked.
- **Study notes:** Fixture appears designed for controlled legacy/edge-state realism, not production-safe account data.

### `config/etc/shadow`
- **Purpose:** Password shadow database fixture paired with `passwd`.
- **Important symbols/config:** Root has hash; most system users `*`; `Debian-exim:!` and `foo:!` locked; aging fields present.
- **Dependencies:** Username-level consistency with `passwd`; interpreted by shadow utilities and login stack.
- **Integration role:** Completes the `/etc` identity set so `grpconv` test runs in a plausible full-system account context.
- **Risks:** Any username mismatch with `passwd` can trigger unrelated parser/consistency failures before target rename failure.
- **Study notes:** Password/aging data is mostly static fixture noise for this test; key value is environmental completeness.

