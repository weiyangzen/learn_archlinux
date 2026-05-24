# Research: sources/base-system/shadow/tests/grouptools/groupadd/27_groupadd_invalid_option/config/etc/gshadow

Source group: `group-006115-27452e09bbd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config/etc/group`
**Purpose**
- Baseline `/etc/group` fixture for `groupadd` test case `27_groupadd_invalid_option`, providing a realistic pre-existing group database.

**Important symbols/configuration**
- Standard group entries in `name:x:GID:members` format.
- Broad system GID coverage (`0`, low system IDs, regular IDs like `100`, and `65534` for `nogroup`).
- Includes distro-typical groups (`sudo`, `www-data`, `plugdev`, `crontab`, `Debian-exim`).

**Dependencies**
- Consumed with matching [`gshadow`](#file-configetcgshadow) content; group names should align across both files.
- Parsed by shadow utilities/group DB logic under test.

**Integration role**
- Establishes pre-test state so `groupadd` option-validation behavior is tested against a non-empty, realistic group namespace.

**Risks**
- Fixture portability risk if test assumptions differ across distros (Debian-specific names present).
- Duplicate/misaligned entries with `gshadow` would cause unrelated failures.

**Study notes**
- Useful for checking how `groupadd` handles collisions/ranges when many common groups already exist.

---

## FILE: `config/etc/gshadow`
**Purpose**
- Secure-group companion fixture for `/etc/group`, used by group-management tools during test execution.

**Important symbols/configuration**
- `name:passwd:admins:members` format.
- Most entries use `*` (locked/disabled group password), while `crontab` and `Debian-exim` use `x`.
- Group name set mirrors `/etc/group`.

**Dependencies**
- Must stay synchronized with [`group`](#file-configetcgroup) by group name.
- Interacts with shadow suite logic that updates both group stores.

**Integration role**
- Prevents the invalid-option test from failing due to missing gshadow state; keeps focus on CLI option parsing/validation.

**Risks**
- Any drift from `/etc/group` can introduce false negatives/positives unrelated to invalid option handling.
- Mixed password markers (`*` vs `x`) may hide assumptions in code paths if test unintentionally touches auth fields.

**Study notes**
- Verify whether this specific test asserts no file mutation on invalid options; if so, both files are key evidence targets.

---

## FILE: `config/etc/passwd`
**Purpose**
- User account fixture providing canonical `/etc/passwd` context for shadow test environment.

**Important symbols/configuration**
- Standard `name:x:UID:GID:gecos:home:shell` entries.
- Includes root/system users and service users (`www-data`, `Debian-exim`, `nobody`).
- UID/GID values align with groups commonly defined in `/etc/group`.

**Dependencies**
- Paired with [`shadow`](#file-configetcshadow) for password-aging/auth fields.
- Indirect dependency for group tools where primary group/user existence checks can occur.

**Integration role**
- Supplies realistic account metadata so group utility behavior is tested in a coherent NSS-like local-files setup.

**Risks**
- Inconsistencies with `/etc/group` GIDs could create side-effect failures outside option-validation scope.
- Minimal user set may not cover edge UID/GID boundary behaviors.

**Study notes**
- For invalid-option tests, passwd data is mostly environmental; still important to confirm test isolation from user-add/mod logic.

---

## FILE: `config/etc/shadow`
**Purpose**
- Secure password/aging fixture backing `/etc/passwd` in the test configuration.

**Important symbols/configuration**
- `name:hash:lastchg:min:max:warn:inactive:expire:reserved` format.
- Locked accounts use `*`; `Debian-exim` uses `!`; root has a legacy MD5-style hash (`$1$...`).
- Consistent aging defaults (`0:99999:7`) for most users.

**Dependencies**
- Must align by username with [`passwd`](#file-configetcpasswd).
- Used by shadow-aware account/group tooling in the same fixture environment.

**Integration role**
- Completes a valid shadow-enabled `/etc` snapshot so `groupadd` invalid-option behavior is exercised without auth-db setup errors.

**Risks**
- Historical hash format is fine for fixture realism but can be misleading if reused for security-related tests.
- Username drift from `/etc/passwd` would break setup semantics before reaching targeted option checks.

**Study notes**
- Likely not the primary assertion surface for this test, but essential for preventing environmental failures that mask CLI parsing outcomes.

