# Research: sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/config/etc/gshadow

Source group: `group-008091-d43881d8f07f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/config/etc/group`
- **Purpose:** Group database fixture for a `usermod` usage test (`-p` and `-U` exclusive).
- **Important symbols/config:** Standard Debian-like system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`), plus service groups (`crontab:101`, `Debian-exim:102`).
- **Dependencies:** Must align with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Baseline `/etc/group` content proving parser/validation behavior in a controlled test root.
- **Risks:** No explicit `foo` group/GID `1000` entry while `passwd` has `foo` with GID `1000`; this cross-file mismatch can break tests that go beyond pure option-usage validation.
- **Study notes:** Useful to verify whether this specific test short-circuits on CLI option conflict before deep account/group consistency checks.

### `sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group`.
- **Important symbols/config:** Most entries use locked marker `*`; `crontab` and `Debian-exim` use `x` in password field.
- **Dependencies:** Name-level correspondence with `/etc/group` is required for full group shadow consistency.
- **Integration role:** Ensures `usermod` has complete group-shadow files present in the test environment.
- **Risks:** Mixed `*` vs `x` markers may expose parser differences if tests unexpectedly touch authentication semantics.
- **Study notes:** Since this is a usage/error test, presence/completeness likely matters more than real-world password policy semantics.

### `sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/config/etc/passwd`
- **Purpose:** User account fixture used by `usermod` test scenario.
- **Important symbols/config:** Includes normal system users and target-like account `foo:x:1000:1000::/nonexistent:/bin/sh`; service user `Debian-exim` has `/bin/false`.
- **Dependencies:** Should map to `/etc/shadow` for each user and to `/etc/group` for primary GIDs.
- **Integration role:** Provides account records that `usermod` would operate on if argument parsing succeeds.
- **Risks:** `foo` exists in `passwd` but not in `shadow`; likely intentional for this usage-only test, but would fail functional password/account update paths.
- **Study notes:** This mismatch is a strong indicator the test asserts early CLI validation (`-p` with `-U`) rather than successful account mutation.

### `sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture corresponding to `passwd`.
- **Important symbols/config:** `root` has hashed password, many system accounts use `*` (locked/no login), `Debian-exim` uses `!` (locked). Standard aging fields (`min=0`, `max=99999`, `warn=7`).
- **Dependencies:** Username parity with `/etc/passwd`; `usermod -p` and `-U` semantics normally act here.
- **Integration role:** Enables testing whether forbidden option combinations are rejected before shadow updates.
- **Risks:** Missing `foo` entry creates intentional inconsistency if test reaches modification logic.
- **Study notes:** Good fixture for checking that mutually exclusive option handling is purely syntactic and non-destructive.

