# Research: sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/config/etc/gshadow

Source group: `group-004946-ff4964ce2230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/config/etc/group`

- **Purpose**: Test fixture for `grpck` in scenario `37_grpck_invalid_option`; provides a realistic `/etc/group` baseline.
- **Important symbols/config**:
  - Standard group entries in `name:passwd:gid:members` format.
  - Mostly system groups (`root`, `daemon`, `bin`, etc.) plus Debian-style service groups (`www-data`, `Debian-exim`).
  - `x` in password field indicates shadowed group passwords (`/etc/gshadow` expected).
- **Dependencies**:
  - Must align with `gshadow` group names.
  - GIDs are referenced by `passwd` primary group IDs.
- **Integration role**:
  - Acts as primary group database input when `grpck` command-line parsing is under test (invalid option case).
  - Gives parser/runtime a non-trivial but valid dataset so failures should come from option handling, not malformed files.
- **Risks**:
  - Fixture portability depends on Debian-like account conventions.
  - If any name/GID drift occurs vs companion files, test may fail for consistency reasons instead of invalid-option behavior.
- **Study notes**:
  - Good candidate for cross-file consistency checks: group-name set parity with `gshadow`; GID usage parity with `passwd`.

---

## `sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/config/etc/gshadow`

- **Purpose**: Companion fixture for shadowed group data used by `grpck`.
- **Important symbols/config**:
  - Format `group:passwd:admins:members`.
  - Most password fields are `*` (locked/unusable), with `crontab` and `Debian-exim` set to `x`.
  - Empty admin/member lists throughout.
- **Dependencies**:
  - Group names should match `/etc/group`.
  - `x` markers rely on `grpck`/shadow semantics for group password handling.
- **Integration role**:
  - Ensures `grpck` can load shadow group metadata during the invalid-option test setup.
  - Supports testing with realistic dual-file group configuration (`group` + `gshadow`).
- **Risks**:
  - Mixed `*`/`x` password markers could trigger validation differences if tool behavior changes across versions.
  - Any mismatch with `/etc/group` can mask intended option-parsing failure.
- **Study notes**:
  - In this fixture, structural validity appears intentional; scenario focus is likely CLI error path, not data repair.

---

## `sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/config/etc/passwd`

- **Purpose**: User account fixture to provide UID/GID context while `grpck` runs.
- **Important symbols/config**:
  - Standard `passwd` format `user:x:uid:gid:gecos:home:shell`.
  - Includes classic system users plus `Debian-exim`.
  - Primary GIDs map into `/etc/group` (e.g., `games` gid 60, `man` gid 12, `nobody` 65534).
- **Dependencies**:
  - Depends on `/etc/group` containing referenced primary groups.
  - Paired with `/etc/shadow` for password aging/auth fields.
- **Integration role**:
  - Provides consistent account namespace so group checking runs in realistic environment.
  - Prevents unrelated missing-account artifacts during `grpck` invocation.
- **Risks**:
  - If a primary GID no longer exists in group fixture, failures may become data-integrity-related.
  - Shell/home path values are legacy-like; usually irrelevant to `grpck` but can affect broader test harness assumptions.
- **Study notes**:
  - Useful to verify all listed GIDs are present in `/etc/group` before attributing failures to option parsing.

---

## `sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/config/etc/shadow`

- **Purpose**: Shadow password fixture complementing `passwd` accounts.
- **Important symbols/config**:
  - Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a legacy MD5-style hash (`$1$...`); many system users use `*`; `Debian-exim` uses `!`.
  - Aging fields are uniform (`0:99999:7`) for most entries.
- **Dependencies**:
  - Username set should match `/etc/passwd`.
  - `grpck` may not directly validate all shadow semantics, but test environment consistency depends on this file.
- **Integration role**:
  - Stabilizes NSS/account context for cktools test harness while exercising `grpck` invalid-option path.
- **Risks**:
  - Legacy hash format may trigger policy/toolchain warnings in stricter environments.
  - Username mismatch with `passwd` could introduce side effects unrelated to option validation.
- **Study notes**:
  - Treat as environmental scaffolding; primary test intent appears CLI behavior, not credential validation.

