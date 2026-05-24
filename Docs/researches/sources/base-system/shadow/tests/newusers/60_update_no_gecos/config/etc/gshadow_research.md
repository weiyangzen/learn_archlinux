# Research: sources/base-system/shadow/tests/newusers/60_update_no_gecos/config/etc/gshadow

Source group: `group-006824-13031b5543c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/60_update_no_gecos/config/etc/group`
- **Purpose:** Fixture group database for a `newusers` test scenario (`60_update_no_gecos`), representing pre-update `/etc/group` state.
- **Important symbols/config:** Standard system groups plus test-relevant entries like `crontab` (GID 101), `Debian-exim` (102), and `foo` (GID 65535, member `foo`).
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group-name coverage.
- **Integration role:** Provides group-side truth for account update behavior; especially validates that user/group relationships survive updates.
- **Risks:** High numeric IDs (`65534`, `65535`) and mixed distro-style defaults can expose parser/validation edge cases; mismatch with `gshadow` can trigger repair or failure paths.
- **Study notes:** `foo` exists as a normal named group with max-ish GID and explicit membership, likely used to stress update logic around existing accounts.

## FILE: `sources/base-system/shadow/tests/newusers/60_update_no_gecos/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture corresponding to the same scenario.
- **Important symbols/config:** Most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`; no administrators or member lists are populated.
- **Dependencies:** Should track names in `/etc/group`; tools like `grpck`/`gshadow` handling may enforce consistency.
- **Integration role:** Lets the test observe whether `newusers` updates maintain or reconcile secure-group records while processing user updates.
- **Risks:** Notably missing `foo` despite `foo` existing in `/etc/group`; this may be intentional to test tolerance/reconciliation, but is a consistency hazard in real systems.
- **Study notes:** Password-marker variation (`*` vs `x`) may intentionally cover branch behavior in parsers/update writers.

## FILE: `sources/base-system/shadow/tests/newusers/60_update_no_gecos/config/etc/passwd`
- **Purpose:** Baseline account database used before running `newusers` update.
- **Important symbols/config:** Contains standard system users and test users; `foo` has UID/GID `65535`, GECOS `User Foo - Gecos Field`, empty home field, shell `/bin/sh`; `Debian-exim` has empty GECOS and `/bin/false`.
- **Dependencies:** Must match `/etc/shadow` by username and `/etc/group` by GID.
- **Integration role:** Core target for `newusers`; case name suggests update input omits GECOS, so this file likely verifies GECOS preservation for existing user(s), especially `foo`.
- **Risks:** Empty home directory field for `foo` and high UID/GID are edge-case inputs; accidental overwrite/blanking of existing GECOS is the likely regression under test.
- **Study notes:** `foo` appears deliberately crafted as a boundary/legacy-format user to catch subtle update semantics.

## FILE: `sources/base-system/shadow/tests/newusers/60_update_no_gecos/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/config:** Most system users are locked (`*`), `Debian-exim` uses `!`, `root` has empty password field, and `foo` has hash `eKzSSVkXDoVUM` with aging fields set.
- **Dependencies:** Username one-to-one with `/etc/passwd`; update tools must preserve field ordering/aging semantics.
- **Integration role:** Ensures account updates do not unintentionally disturb shadow state while modifying other user attributes.
- **Risks:** Legacy-looking short hash for `foo` and mixed lock markers (`*`, `!`, empty) can exercise compatibility code paths; mishandling may alter login lock status.
- **Study notes:** Presence of a real hash for `foo` versus locked service accounts suggests `foo` is the primary behavioral probe in this test family.

