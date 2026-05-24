# Research: sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config/etc/login.defs

Source group: `group-005344-a23d0e75bd5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config/etc/group`
- **Purpose:** Fixture `group` database for a `grpck` failure-path test (`sort gshadow rename failure`).
- **Important symbols/config:** Standard `name:passwd:gid:members` entries; mostly system groups plus `foo:x:1000:foo`. `crontab`/`Debian-exim` use `x` in group password field.
- **Dependencies:** Must stay consistent with `gshadow` (same group names/order), and with `passwd` for member existence (`foo`).
- **Integration role:** Primary input `grpck` validates and may attempt to normalize/sort against `gshadow`.
- **Risks:** Any name/order drift from `gshadow` can change which validation path triggers, masking the intended rename-failure scenario.
- **Study notes:** Check bidirectional consistency: group names, membership (`foo`), and relative ordering vs `gshadow`.

### `sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config/etc/gshadow`
- **Purpose:** Shadow group database paired with the fixture `group` file.
- **Important symbols/config:** `name:passwd:admins:members`; most entries use `*`, while `crontab` and `Debian-exim` use `x`; `foo:*::foo`.
- **Dependencies:** Directly coupled to `/etc/group`; `grpck` cross-checks both files.
- **Integration role:** Target likely rewritten/sorted by `grpck`; test name indicates failure during rename of this rewritten file.
- **Risks:** Small edits to order/content can move test from filesystem-rename failure into semantic mismatch failure.
- **Study notes:** For this test family, ordering in `gshadow` is likely deliberate because sort/rename behavior is under test.

### `sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config/etc/login.defs`
- **Purpose:** Baseline shadow-suite runtime config included in fixture environment.
- **Important symbols/config:** `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`, UID/GID ranges (`UID_MIN 1000`, `GID_MIN 100`), logging toggles, password-aging defaults.
- **Dependencies:** Parsed by shadow utilities broadly; not specific to `grpck` semantics but provides stable expected environment.
- **Integration role:** Prevents tool behavior differences caused by missing defaults in test sandbox.
- **Risks:** Changing global defaults may alter utility behavior/noise in tests, reducing reproducibility.
- **Study notes:** Treat as “known-good distro-style defaults”; likely shared across multiple test fixtures.

### `sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config/etc/passwd`
- **Purpose:** User account fixture for identity cross-checks.
- **Important symbols/config:** Standard system users plus `foo:x:1000:1000::/home/foo:/bin/false`; service accounts mostly `/bin/sh` or `/bin/false`.
- **Dependencies:** Must align with `group`/`gshadow` membership and GIDs (e.g., `foo` user/group linkage).
- **Integration role:** Supports validity checks where group members referenced in `group`/`gshadow` must exist.
- **Risks:** Removing/renaming `foo` or mismatching GIDs can create unrelated failures.
- **Study notes:** Minimal human users; primarily system-account topology plus one synthetic user (`foo`) to exercise membership paths.

### `sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config/etc/shadow`
- **Purpose:** Password-shadow fixture matching `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:...`; locked service accounts (`*`/`!`), `root` has legacy MD5-style hash, `foo` locked (`!`).
- **Dependencies:** Must contain entries corresponding to `passwd` users for consistency in full account-db fixtures.
- **Integration role:** Likely ancillary for this specific `grpck` failure, but included to emulate realistic `/etc` state for shadow tools.
- **Risks:** Inconsistency with `passwd` can introduce side failures in broader test harness flows.
- **Study notes:** Security strength of hashes is irrelevant here; this is deterministic test data, not production policy.

