# Research: sources/base-system/shadow/tests/usertools/useradd/34_useradd_default_GROUP_GID/data/shadow

Source group: `group-007832-4c568312936c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/34_useradd_default_GROUP_GID/data/passwd`

- **Purpose:** Static `passwd` fixture defining the pre-test account database state for `useradd` test case `34_useradd_default_GROUP_GID`.
- **Important symbols/configuration:**  
  - `foo:x:1000:10::/tmp/foo:/bin/foobar` is the key row. It pins `foo` to `UID=1000`, `GID=10` (group `uucp` in this fixture), custom home, and nonstandard shell path.  
  - Presence of many system users (`root`, `daemon`, `nobody`, etc.) creates realistic UID/GID occupancy and baseline ordering.  
  - Mix of login shells (`/bin/sh`, `/bin/bash`, `/bin/false`, `/bin/sync`) helps ensure parser behavior with varied shell fields.
- **Dependencies:** Consumed with matching `shadow` fixture; interpreted by Shadow test tooling and `useradd` test harness logic for account/group resolution.
- **Integration role:** Acts as input state before invoking `useradd` under “default GROUP/GID” behavior; expected results are likely diffed against this baseline.
- **Risks:**  
  - Hard-coded numeric IDs can become brittle if test expectations assume exact UID/GID allocation strategy.  
  - Nonexistent shell (`/bin/foobar`) may trigger environment-specific validation paths if test setup accidentally performs shell existence checks.  
  - If parser normalization changes (field count, empty gecos handling), this fixture could fail unrelated logic.
- **Study notes:**  
  - Focus on why `foo` starts with `GID=10` in a test named for default group GID; it is likely the control case for verifying whether `useradd` preserves/overrides group assignment defaults.  
  - Cross-check how primary group defaults are computed (`/etc/default/useradd`, `login.defs`, and CLI flags) when reading corresponding test script/assertions.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/34_useradd_default_GROUP_GID/data/shadow`

- **Purpose:** Companion `shadow` fixture for the same test case, defining password-aging and lock state for the accounts listed in `passwd`.
- **Important symbols/configuration:**  
  - `foo:!:@TODAY@:0:99999:7:12:13849:` is the focal entry. `!` indicates locked password; `@TODAY@` is a substitution token for deterministic “last change” date at runtime.  
  - Most system accounts use `*` with `12977:0:99999:7:::` baseline aging values.  
  - `Debian-exim:!:` differs from `*`, preserving a separate lock-style pattern in fixture coverage.
- **Dependencies:** Requires harness preprocessing to replace `@TODAY@`; must align with `passwd` user list (`foo` and system accounts) for consistency.
- **Integration role:** Provides authentication/aging metadata needed when `useradd` updates or appends account records; enables assertions around date fields and lock semantics.
- **Risks:**  
  - If `@TODAY@` substitution is skipped or timezone/day-boundary handling changes, test becomes flaky.  
  - Variation in shadow field interpretation across libc/tools can affect portability.  
  - Mismatch between `passwd` and `shadow` user sets can produce false negatives unrelated to target behavior.
- **Study notes:**  
  - Verify where `@TODAY@` is expanded and whether it uses UTC or local day count.  
  - Check whether test assertions compare exact aging fields or only lock/default-group side effects, to avoid overfitting fixture edits.

