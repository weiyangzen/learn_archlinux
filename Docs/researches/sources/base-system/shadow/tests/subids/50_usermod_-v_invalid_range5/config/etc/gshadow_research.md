# Research: sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/gshadow

Source group: `group-007175-f7297c20acd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/group`
- **Purpose:** Baseline group database fixture for a `shadow` subids test case (`50_usermod_-v_invalid_range5`).
- **Important symbols/config:** Standard `/etc/group` format `name:passwd:GID:members`; includes many system groups plus user group `foo:x:1000:` and membership references to `foo` in groups like `adm`, `lp`, `fax`, `floppy`, `users`.
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and be cross-checked against `/etc/gshadow` for admin/member lists.
- **Integration role:** Provides group-state context while `usermod` subid logic is exercised; helps ensure account/group state is realistic, not minimal.
- **Risks:** Some membership data appears intentionally inconsistent with `gshadow` (e.g., `tty`, `users`), which can confuse tests if code expects strict sync.
- **Study notes:** Track `foo` (UID/GID 1000) across all auth/account files; this fixture likely tests behavior under imperfect but parseable NSS-style data.

### `sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture paired with `/etc/group`.
- **Important symbols/config:** `/etc/gshadow` format `group:passwd:admins:members`; mostly `*` (no valid group password), with a few explicit admin/member assignments (`fax`, `cdrom`, `adm`, etc.).
- **Dependencies:** Semantic pair with `/etc/group`; group names must exist there for coherent test behavior.
- **Integration role:** Ensures tools touching group records can parse shadow-group data while subid operations run.
- **Risks:** Deliberate divergences from `/etc/group` membership may trigger edge paths in syncing/validation code; tests must avoid assuming perfect parity.
- **Study notes:** Verify whether test harness reads `gshadow` directly or only requires syntactic validity.

### `sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/passwd`
- **Purpose:** User account fixture defining system users plus target account `foo`.
- **Important symbols/config:** `/etc/passwd` format `user:passwd:UID:GID:GECOS:home:shell`; `foo:x:1000:1000::/home/foo:/bin/false`, `nobody` at 65534, typical Debian-like system accounts.
- **Dependencies:** Primary GID link to `/etc/group` (`foo` group at GID 1000); shadow password state delegated to `/etc/shadow`.
- **Integration role:** Anchors identity data used by `usermod` when mutating subordinate ID allocations.
- **Risks:** Non-login shell (`/bin/false`) and minimal GECOS/home setup are fine for tests but not representative of interactive users.
- **Study notes:** `foo` is clearly the principal test subject; keep UID/GID continuity in mind when evaluating subuid/subgid modifications.

### `sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture corresponding to `/etc/passwd`.
- **Important symbols/config:** `/etc/shadow` format with hashes/locks; system accounts mostly `*`, `Debian-exim` and `foo` locked (`!`), root has hash and aging fields.
- **Dependencies:** One-to-one username mapping with `/etc/passwd`.
- **Integration role:** Provides a complete account database so `usermod` runs in realistic account-management context.
- **Risks:** If any test code unexpectedly enforces login viability, locked accounts (`!`) could alter behavior.
- **Study notes:** For subid-range testing, shadow content is mostly environmental; main value is structural completeness.

### `sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/subgid`
- **Purpose:** Initial subordinate GID allocation state for target user.
- **Important symbols/config:** Single mapping `foo:100000:10000` (start,count), representing a 10k subordinate GID block.
- **Dependencies:** Username must exist in `/etc/passwd`; behavior typically coordinated with subid-aware `usermod` paths.
- **Integration role:** Baseline for validating subgid handling when subuid-related invalid-range logic is tested nearby.
- **Risks:** Only one range here vs multiple in `subuid` may intentionally create asymmetry; tools assuming mirrored subuid/subgid state could behave differently.
- **Study notes:** Check whether this test expects no subgid change while subuid validation fails.

### `sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/subuid`
- **Purpose:** Core subordinate UID fixture likely targeted by `usermod -v` invalid-range test.
- **Important symbols/config:** Two ranges for same user: `foo:100000:10000` and `foo:200000:10000` (non-contiguous, non-overlapping).
- **Dependencies:** Parsed by shadow subid libraries/tools; tied to existing `foo` account.
- **Integration role:** Supplies multi-range baseline so test can attempt an invalid `-v` range operation against preexisting allocations.
- **Risks:** Multiple entries per user exercise parser/update complexity; bugs can cause duplicate, dropped, or wrongly merged ranges.
- **Study notes:** This file is the highest-signal artifact for understanding what “invalid_range5” is targeting; compare intended operation against these existing blocks first.

