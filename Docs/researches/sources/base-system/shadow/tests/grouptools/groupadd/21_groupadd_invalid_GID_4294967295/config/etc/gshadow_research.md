# Research: sources/base-system/shadow/tests/grouptools/groupadd/21_groupadd_invalid_GID_4294967295/config/etc/gshadow

Source group: `group-006091-b575b01b5573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config/etc/group`
- **Purpose**: Baseline group database fixture for the `groupadd` negative test `21_groupadd_invalid_GID_4294967295`.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Contains typical system groups (`root`, `daemon`, `sudo`, etc.) and high boundary-style entry `nogroup:x:65534:`.
  - No existing group with GID `4294967295`, preserving the test’s “invalid input” condition.
- **Dependencies**:
  - Must stay schema-compatible with tools in shadow’s grouptools (`groupadd`, group parsers).
  - Cross-file consistency expected with `gshadow` (same group names).
- **Integration role**:
  - Supplies deterministic initial state before invoking `groupadd -g 4294967295 ...`.
  - Helps ensure failure is due to invalid GID, not fixture corruption/collision.
- **Risks**:
  - If group names diverge from `gshadow`, test failures may be misleading.
  - If a parser treats unsigned max (`2^32-1`) differently per platform, behavior may vary.
- **Study notes**:
  - `65534` presence is useful boundary context: valid high-ish reserved value vs invalid `4294967295`.

## FILE: `config/etc/gshadow`
- **Purpose**: Shadow group metadata fixture paired with `/etc/group` for the same invalid-GID test.
- **Important symbols/config**:
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x`.
  - Group name set mirrors `/etc/group`.
- **Dependencies**:
  - Consumed by shadow utilities when shadow group support is enabled.
  - Relies on strict name alignment with `/etc/group`.
- **Integration role**:
  - Keeps the group database pair coherent so `groupadd` path under test is isolated to GID validation.
- **Risks**:
  - Mismatch with `/etc/group` can trigger unrelated consistency errors.
  - Variant semantics of `*` vs `x` are implementation-sensitive but usually acceptable in fixtures.
- **Study notes**:
  - In this test, password/admin/member columns are intentionally minimal; identity mapping is the key property.

## FILE: `config/etc/passwd`
- **Purpose**: User account fixture providing baseline UID/GID namespace for the test environment.
- **Important symbols/config**:
  - Standard `/etc/passwd` format: `name:passwd:UID:GID:gecos:home:shell`.
  - Includes system accounts and `nobody` at `65534:65534`.
  - Primary GIDs reference groups expected in `/etc/group` (e.g., `www-data:33`, `Debian-exim:102`).
- **Dependencies**:
  - Parsed by libc/shadow account routines during tool startup and consistency checks.
  - Should remain consistent with `/etc/group` for primary GID references.
- **Integration role**:
  - Provides realistic account landscape; prevents false positives from missing core accounts/groups.
- **Risks**:
  - Broken UID/GID references could fail tests for reasons unrelated to invalid target GID.
  - Account set is distro-shaped (Debian-like), which may differ from other fixture conventions.
- **Study notes**:
  - Presence of `65534` again reinforces upper-bound comparisons relevant to rejecting `4294967295`.

## FILE: `config/etc/shadow`
- **Purpose**: Password-shadow fixture paired with `/etc/passwd` to complete account DB state.
- **Important symbols/config**:
  - `/etc/shadow` format includes hash/aging fields.
  - Most system users have `*` (disabled login); `Debian-exim` has `!`; `root` has an old-style hash string.
  - Aging values are populated but not central to this groupadd test.
- **Dependencies**:
  - Consumed by shadow-aware account tooling during initialization/validation.
  - Must align one-to-one with usernames in `/etc/passwd`.
- **Integration role**:
  - Ensures full, coherent passwd/shadow pair so grouptool execution path is not disrupted by account DB errors.
- **Risks**:
  - Username drift from `/etc/passwd` can cause setup or parser failures.
  - Hash/aging realism is unnecessary for this test and could distract if modified.
- **Study notes**:
  - For this work item, the critical property is structural consistency, not authentication behavior.

