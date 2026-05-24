# Research: sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/config/etc/login.defs

Source group: `group-005354-ed222cbe3806`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/config/etc/group`
- **Purpose:** Primary group database fixture for a `grpconv` failure test case; provides the pre-conversion `/etc/group` state.
- **Important symbols/configuration:** Standard system groups plus `foo:abc:1000:`. The `foo` entry is key: it has a non-placeholder group password (`abc`) and GID `1000`.
- **Dependencies:** Must be interpreted together with `/etc/gshadow` (shadow group data) and `/etc/passwd` (user primary GIDs).
- **Integration role:** Supplies input that `grpconv` should normalize (typically moving group passwords into `gshadow` and marking group password field appropriately).
- **Risks:** Plaintext-like group password value (`abc`) is insecure in real systems but intentional in fixtures; inconsistency with `gshadow` can trigger conversion paths and edge handling.

### `sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/config/etc/gshadow`
- **Purpose:** Shadow-group database fixture paired with `/etc/group` for the same failure scenario.
- **Important symbols/configuration:** Contains matching group names, mostly `*::`; includes `foo:*::` and locked-style entries like `crontab:x::`, `Debian-exim:x::`.
- **Dependencies:** Coupled tightly to `/etc/group` entry names/order for conversion and synchronization checks.
- **Integration role:** Represents existing shadow-group state before `grpconv` runs, enabling test coverage of merge/update behavior.
- **Risks:** Any name mismatch between `group` and `gshadow` can drive error paths; this is likely part of what the failure harness validates.

### `sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/config/etc/login.defs`
- **Purpose:** Global shadow/login utility configuration fixture in the test environment.
- **Important symbols/configuration:** Includes `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`, `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`, password aging defaults, logging flags.
- **Dependencies:** Parsed by shadow utilities for policy defaults; not the main data source for group conversion content, but part of runtime config context.
- **Integration role:** Stabilizes utility behavior in tests so `grpconv` executes under predictable policy settings.
- **Risks:** Large legacy config includes many PAM-obsoleted fields/comments; tests must avoid assuming deprecated keys affect behavior.

### `sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/config/etc/passwd`
- **Purpose:** User account database fixture aligned to group fixtures.
- **Important symbols/configuration:** `foo:abc:1000:1000::/nonexistent:/bin/sh` links user `foo` to primary GID `1000`, matching group `foo`.
- **Dependencies:** Cross-references `/etc/group` GIDs and `/etc/shadow` usernames.
- **Integration role:** Provides account/group consistency needed for realistic conversion testing, especially around the `foo` principal.
- **Risks:** Uses placeholder/legacy password markers in passwd field (`*`, `abc`) and non-login shells for service users; acceptable for fixtures but not production-safe.

### `sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/config/etc/shadow`
- **Purpose:** Shadow password database fixture complementing `/etc/passwd`.
- **Important symbols/configuration:** Root has an old-style hash; many system users use `*`; `Debian-exim` and `foo` are `!`-locked; aging fields are populated.
- **Dependencies:** Must align with `/etc/passwd` usernames for parser and account-state coherence.
- **Integration role:** Ensures the test environment resembles a full shadow-enabled system while focusing failure injection on `grpconv` group-file operations.
- **Risks:** Contains realistic-but-sensitive credential formats (hash/lock markers); test harness should treat as fixture data only, never reused operationally.

### Cross-file study notes
- The `foo` principal is the intentional pivot: appears in all identity files with UID/GID `1000` and divergent group-password representation between `group` (`abc`) and `gshadow` (`*`).
- This directory name indicates a rename-failure scenario; these files appear to define baseline state, while the actual rename failure is likely injected by test harness logic outside these config files.
- Key research follow-up is the corresponding test driver/assertions to confirm expected post-`grpconv` behavior and exact failure mode (atomic rename rollback, partial-write protection, error code expectations).

