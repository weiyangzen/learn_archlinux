# Research: sources/base-system/shadow/tests/failures/usermod/16_usermod_-W_open_subgid_failure/config/etc/login.defs

Source group: `group-005645-784ad9ab4b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for the failure test fixture.
- **Important symbols/config:**
  - `foo:x:1000:` creates the primary group for test user `foo`.
  - Standard system groups (`root`, `shadow`, `sudo`, etc.) provide realistic namespace.
- **Dependencies:** Must stay consistent with `passwd` (`foo` has GID 1000) and `gshadow` (matching group entries).
- **Integration role:** `usermod` may parse/lock this file even when testing `subgid` error handling, so valid group state prevents unrelated failures.
- **Risks:** Any mismatch with `gshadow` or missing `foo` group can shift failure cause away from intended `open_subgid_failure`.
- **Study notes:** This file appears intentionally “normal” to isolate subgid-open behavior.

### `config/etc/gshadow`
- **Purpose:** Shadowed group metadata paired with `group`.
- **Important symbols/config:**
  - One entry per group; mostly `*` (no group password), some `x`.
  - `foo:x::` mirrors `group` entry for `foo`.
- **Dependencies:** Structural parity with `group` is critical for shadow tools.
- **Integration role:** Ensures `usermod` can pass group-shadow validation before reaching subgid operations.
- **Risks:** Desync with `group` would create early parse/update failures unrelated to target test.
- **Study notes:** Minimal member/admin lists keep fixture deterministic.

### `config/etc/login.defs`
- **Purpose:** Global shadow-suite defaults loaded by account tools.
- **Important symbols/config:**
  - `UID_MIN 1000`, `GID_MIN 100` align with `foo` as a regular user/group.
  - `USERGROUPS_ENAB yes` matches Debian-like behavior.
  - No explicit `SUB_UID_*` / `SUB_GID_*` knobs present in this fixture.
- **Dependencies:** Read by `usermod` and related tools for policy defaults.
- **Integration role:** Provides realistic environment while not overriding subordinate-ID policy explicitly.
- **Risks:** If code path depends on absent subid defaults, behavior can vary by compiled-in defaults/version.
- **Study notes:** Large file is mostly baseline noise; key point is absence of custom subid settings.

### `config/etc/passwd`
- **Purpose:** User account database for fixture.
- **Important symbols/config:**
  - `foo:x:1000:1000::/home/foo:/bin/false` is the target-style non-login user.
  - Standard system users included for realism.
- **Dependencies:** `foo` must match `group`/`shadow` identity records.
- **Integration role:** `usermod` target resolution and account locking/update flow starts here.
- **Risks:** UID/GID mismatch or missing `foo` would invalidate `usermod -W` scenario.
- **Study notes:** `/bin/false` shell indicates account is service/test-oriented, not interactive.

### `config/etc/shadow`
- **Purpose:** Password aging/lock state companion to `passwd`.
- **Important symbols/config:**
  - `foo:!:` and `Debian-exim:!:` are locked accounts.
  - Most system users use `*`; root has legacy hash.
- **Dependencies:** Must align 1:1 with `passwd` usernames.
- **Integration role:** Keeps account metadata consistent so `usermod` reaches subordinate-ID handling path.
- **Risks:** Format or username drift can trigger parser/update errors before subgid open failure.
- **Study notes:** Aging fields are conventional and not the focus of this test.

### `config/etc/subgid`
- **Purpose:** Subordinate GID mapping file under test.
- **Important symbols/config:** File is present but empty.
- **Dependencies:** Consumed by `usermod` subid logic (`-w/-W` family).
- **Integration role:** Baseline empty content avoids semantic conflicts; failure case likely depends on open/lock fault injection external to content.
- **Risks:** Empty but readable file normally should not fail; test name implies harness manipulates open conditions (permissions/path/FD behavior).
- **Study notes:** Key artifact for this scenario; content neutrality helps isolate open failure handling.

### `config/etc/subuid`
- **Purpose:** Companion subordinate UID mapping file.
- **Important symbols/config:** Also empty.
- **Dependencies:** Often touched alongside `subgid` in shared subid code paths.
- **Integration role:** Provides complete subid environment even when this specific test targets `subgid` open failure.
- **Risks:** If tool unexpectedly requires non-empty mappings, behavior may diverge by version.
- **Study notes:** Presence of both empty subid files suggests fixture aims to avoid parse-related noise and focus on file-open error path.

