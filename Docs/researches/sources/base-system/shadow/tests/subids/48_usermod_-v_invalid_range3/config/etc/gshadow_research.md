# Research: sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/gshadow

Source group: `group-007167-92e14d9e79c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/group`
- **Purpose:** Group database fixture for a shadow test case around `usermod -v` invalid subordinate-ID range handling.
- **Important symbols/config:**
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Test user `foo` exists as primary group `foo:x:1000:` and appears in multiple supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Mix of system groups (low GIDs) and regular groups (`users` GID 100, `foo` GID 1000).
- **Dependencies:** Must align with `passwd` (usernames/GIDs) and `gshadow` (group names and membership/admin lists).
- **Integration role:** Provides group membership context for account mutation logic while subuid/subgid edits are tested.
- **Risks:** Any mismatch with `gshadow` or missing referenced users can cause side effects unrelated to subid validation, making test failures ambiguous.
- **Study notes:** `foo` is intentionally well-populated in groups, useful for ensuring `usermod -v` behavior is isolated from ordinary group edits.

## FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/gshadow`
- **Purpose:** Secure group metadata companion to `group` for the same fixture.
- **Important symbols/config:**
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (no direct group password use), while `crontab`/`Debian-exim` use `x`.
  - `foo` appears in selected admin/member fields (e.g., `fax`, `cdrom`, `floppy`, `adm`).
- **Dependencies:** Must stay name-synchronized with `/etc/group`; member/admin principals should exist in `/etc/passwd`.
- **Integration role:** Ensures group-security data is present so user-management commands run in realistic NSS/shadow conditions.
- **Risks:** `group` vs `gshadow` membership differences (e.g., `tty`) can be intentional but may mask root cause if tests assume strict parity.
- **Study notes:** Presence of both admin and member placements for `foo` helps expose parsing/update edge cases when user records are modified.

## FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/passwd`
- **Purpose:** User account fixture defining identities that subuid/subgid operations target.
- **Important symbols/config:**
  - `/etc/passwd` format: `user:passwd:UID:GID:gecos:home:shell`.
  - Target account: `foo:x:1000:1000::/home/foo:/bin/false`.
  - Includes typical system/service accounts and `nobody` UID/GID `65534`.
- **Dependencies:** Must match `/etc/shadow` for user names and `/etc/group` for primary GIDs.
- **Integration role:** Establishes account existence and primary IDs before `usermod -v` manipulates subordinate UID ranges.
- **Risks:** If `foo` missing or UID/GID mismatched, test could fail before reaching subordinate-range validation path.
- **Study notes:** Non-login shell for `foo` indicates fixture focus is metadata integrity, not interactive authentication.

## FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/shadow`
- **Purpose:** Password-aging/lock state backing file for users in `passwd`.
- **Important symbols/config:**
  - `/etc/shadow` format includes hash/lock marker and aging fields.
  - `foo:!:` and `Debian-exim:!:` indicate locked password entries.
  - Most system accounts use `*` and common aging defaults (`0:99999:7`).
- **Dependencies:** One-to-one username alignment with `/etc/passwd`.
- **Integration role:** Provides complete account database so test execution uses shadow-aware code paths.
- **Risks:** Username drift between `passwd` and `shadow` can create hard failures unrelated to subid logic.
- **Study notes:** Locked `foo` reduces auth-related variability while allowing account modification tests.

## FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/subgid`
- **Purpose:** Baseline subordinate GID allocation for `foo`.
- **Important symbols/config:**
  - Format: `user:start:count`.
  - Single range: `foo:100000:10000`.
- **Dependencies:** References existing user `foo` in `/etc/passwd`.
- **Integration role:** Acts as control data while test likely focuses on invalid `-v` (subuid) range handling.
- **Risks:** Overlap/conflict checks with subuid/subgid policies may differ by code path; malformed parsing here can misattribute failure.
- **Study notes:** Single-entry simplicity suggests test emphasis is on subuid complexity rather than subgid.

## FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/subuid`
- **Purpose:** Core fixture for subordinate UID range behavior under `usermod -v`.
- **Important symbols/config:**
  - Two ranges for same user:
  - `foo:100000:10000`
  - `foo:200000:10000`
- **Dependencies:** Requires valid `foo` user; consumed by shadow subid parsing/update logic.
- **Integration role:** Creates multi-range starting state likely used to trigger/verify “invalid range” handling in this test case.
- **Risks:** Multi-entry semantics are sensitive: ordering, overlap checks, and replacement logic can vary; small parser differences can change expected outcome.
- **Study notes:** This is the highest-value file for understanding `invalid_range3`; investigate test driver assertions against these exact two ranges first.

