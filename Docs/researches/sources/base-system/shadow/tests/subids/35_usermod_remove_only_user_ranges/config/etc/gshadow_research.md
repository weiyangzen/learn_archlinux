# Research: sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/gshadow

Source group: `group-007115-50643b8dc2ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/group`
- **Purpose:** Group database fixture for a Shadow test case focused on `usermod` behavior with subordinate ID cleanup.
- **Important symbols/configuration:** Includes standard system groups plus test user `foo` (GID 1000). `foo` appears as a member of multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`), creating realistic non-trivial membership state.
- **Dependencies:** Must stay consistent with `passwd` (`foo` UID/GID 1000) and `gshadow` group entries.
- **Integration role:** Provides baseline group membership context so test assertions can isolate subid changes from unrelated account/group metadata.
- **Risks:** Inconsistency with `gshadow` or `passwd` could cause test failures unrelated to subid logic.
- **Study notes:** Presence of many system groups suggests fixture is intentionally close to Debian-like defaults, reducing false positives from overly synthetic input.

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture paired with `group`.
- **Important symbols/configuration:** Mirrors group names; contains admin/member fields that differ from `group` in places (e.g., `tty`, `fax`, `cdrom`), useful for parser/update-path coverage.
- **Dependencies:** Must structurally align with `group` entries by group name.
- **Integration role:** Ensures `usermod`-driven operations run in an environment where both group backends exist, as in real systems.
- **Risks:** Divergence between `group` and `gshadow` membership semantics can mask root cause during debugging.
- **Study notes:** Password placeholders (`*`, `x`) indicate locked/non-login group-password behavior; test focus is not authentication but file mutation correctness.

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/passwd`
- **Purpose:** Account database fixture defining system users plus target user `foo`.
- **Important symbols/configuration:** `foo:x:1000:1000::/home/foo:/bin/false`; `root` present; many service accounts. `foo` has disabled shell (`/bin/false`) to keep fixture non-interactive.
- **Dependencies:** Should match `shadow` for account names and align with `group` primary GID mapping.
- **Integration role:** Supplies canonical user existence and UID/GID identity needed for subuid/subgid owner resolution.
- **Risks:** If `foo` missing or UID/GID mismatched, subid operation semantics may shift from “update existing user” to error path.
- **Study notes:** Fixture separates “normal account metadata” from subordinate ID metadata, letting tests validate only subid-specific side effects.

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/shadow`
- **Purpose:** Shadow password fixture paired with `passwd`.
- **Important symbols/configuration:** Most system users use `*`; `Debian-exim` and `foo` use `!` (locked). Aging fields are populated uniformly.
- **Dependencies:** Must stay name-aligned with `passwd`.
- **Integration role:** Completes expected account file set so `usermod` code paths run under realistic `/etc` state.
- **Risks:** Name mismatch with `passwd` can produce unrelated account DB errors.
- **Study notes:** No evidence this test targets password aging; this file is primarily environmental completeness.

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/subgid`
- **Purpose:** Core subordinate GID fixture for the test scenario.
- **Important symbols/configuration:**  
  `root:100000:10000`  
  `foo:100000:10000`  
  `foo:200000:10000`  
  `foo:100000:10000` (duplicate of first `foo` range)
- **Dependencies:** Logical pair with `subuid`; both consumed by Shadow subid management tooling.
- **Integration role:** Encodes overlapping and duplicate ranges to verify that `usermod` removes only ranges belonging to the target user without touching other owners (notably `root`).
- **Risks:** Duplicate entries can expose idempotency/order bugs; overlapping owner ranges may trigger accidental cross-user deletion if ownership filtering is wrong.
- **Study notes:** This file is likely the main assertion surface for “remove only user ranges” in GID domain.

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/subuid`
- **Purpose:** Core subordinate UID fixture mirroring `subgid` complexity.
- **Important symbols/configuration:**  
  `foo:100000:10000`  
  `foo:200000:10000`  
  `root:100000:10000`  
  `foo:100000:10000` (duplicate)
- **Dependencies:** Must be interpreted alongside `subgid`; account names depend on `passwd`.
- **Integration role:** Provides UID-side validation for the same ownership-scoped deletion behavior under `usermod`.
- **Risks:** Shared start/count between `foo` and `root` can reveal bugs where implementation matches by range only rather than `(owner, range)`.
- **Study notes:** Ordering differs slightly from `subgid`, which can help catch implementations that accidentally rely on fixed ordering rather than stable matching logic.

