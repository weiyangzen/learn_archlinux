# Research: sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/config/etc/gshadow

Source group: `group-007898-bed538fd8ce5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/config/etc/group`
- **Purpose:** Group database fixture for the `useradd` “already exists” test scenario.
- **Important symbols/config:** Contains many standard system groups plus `foo:x:1000:`; `foo` is the key preexisting identity marker.
- **Dependencies:** Must align with `passwd` (user primary GID), and with `gshadow` entries for group-name parity.
- **Integration role:** Seed input consumed by test harness when `useradd` resolves existing names/GIDs.
- **Risks:** Fixture inconsistency across `group`/`gshadow` (missing or mismatched `foo`) can cause false failures unrelated to `useradd` logic.
- **Study notes:** `foo` group at GID 1000 likely pairs with `foo` user UID/GID 1000 in companion files.

## `sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/config/etc/gshadow`
- **Purpose:** Secure group database fixture matching `group`.
- **Important symbols/config:** `foo:!::` indicates locked/disabled group password; most groups use `*`; some (`crontab`, `Debian-exim`) use `x`.
- **Dependencies:** Name-level correspondence with `group` is required; tools may validate presence/order independently.
- **Integration role:** Ensures `useradd` path is tested with both classic and shadowed group metadata present.
- **Risks:** Divergence from `group` can shift test behavior from “user exists” to config-integrity errors.
- **Study notes:** Password field variety (`*`, `x`, `!`) reflects realistic distro data and may exercise parser edge handling.

## `sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/config/etc/passwd`
- **Purpose:** User account fixture for the scenario where target user already exists.
- **Important symbols/config:** Includes `foo:x:1000:1000::/nonexistent:/bin/sh`; this is the expected collision target for `useradd foo`.
- **Dependencies:** `foo` GID 1000 should exist in `group`; `foo` login entry should have matching `shadow` row.
- **Integration role:** Primary source for username/UID existence checks in `useradd`.
- **Risks:** If `foo` is removed/renamed or UID/GID mismatch is introduced, the test may no longer validate the intended failure path.
- **Study notes:** System-style account set suggests fixture was modeled from Debian-like defaults to keep parser behavior realistic.

## `sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/config/etc/shadow`
- **Purpose:** Shadow password fixture corresponding to `passwd`.
- **Important symbols/config:** `foo:*:12977:0:99999:7:::` provides an existing shadow entry for `foo`; `root` has an actual hash, many others are locked (`*`/`!`).
- **Dependencies:** Must contain all `passwd` users (including `foo`) for consistent account state.
- **Integration role:** Supports `useradd` behavior under a shadow-enabled account database, not just plain `passwd`.
- **Risks:** Missing `foo` shadow line may cause alternate error paths (account DB inconsistency) instead of clean “already exists.”
- **Study notes:** Aging fields are uniform and likely irrelevant to this case; existence/consistency is the key signal.

