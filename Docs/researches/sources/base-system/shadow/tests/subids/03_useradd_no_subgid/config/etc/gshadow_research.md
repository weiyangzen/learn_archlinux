# Research: sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/gshadow

Source group: `group-006987-0fb620f2643b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/group`
- **Purpose:** Baseline group database fixture for a Shadow test scenario (`useradd_no_subgid`), likely used to control GID allocation and membership outcomes.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, `www-data`, `nogroup`, etc.) with fixed GIDs.
  - No member lists populated (empty 4th field), minimizing side effects from supplementary memberships.
  - Includes `users:x:100:` and service groups (`crontab:101`, `Debian-exim:102`) to emulate a Debian-like base.
- **Dependencies:** Parsed together with `gshadow`; consumed by `useradd`/NSS-compatible account tools during test execution.
- **Integration role:** Establishes deterministic pre-state so test logic can isolate subgid behavior rather than baseline group variability.
- **Risks:** If test assertions assume distro-specific GID layout, fixture portability is limited; drift between `group` and `gshadow` can cause false failures.
- **Study notes:** Check whether the test expects *new* primary group creation or reuse of existing groups, since this file defines available IDs.

### `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/gshadow`
- **Purpose:** Secure group shadow counterpart to `etc/group` fixture.
- **Important symbols/config:**
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x`, indicating password pointer semantics typical of shadow-managed setups.
  - Admin/member fields empty across all groups.
- **Dependencies:** Must remain aligned line-by-line by group name with `etc/group`.
- **Integration role:** Prevents group-password/auth edge cases from influencing the subgid-focused test.
- **Risks:** Inconsistency with `group` (missing/extra entries) may break group database validation paths before subgid logic is reached.
- **Study notes:** Verify test harness checks group DB consistency; if so, this file is part of precondition validation, not core assertion target.

### `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/passwd`
- **Purpose:** Baseline user account fixture for the test environment.
- **Important symbols/config:**
  - Only system/service accounts plus `nobody`; no regular interactive user pre-created.
  - Shells mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.
  - UID/GID mapping reflects Debian-like defaults (e.g., `www-data:33:33`).
- **Dependencies:** Used with `shadow`, `group`, and NSS lookup by `useradd` and related tools.
- **Integration role:** Defines existing UID/GID namespace so `useradd` behavior is reproducible when creating the test user without subgid allocation.
- **Risks:** UID/GID assumptions may be brittle if test logic expects exact numeric ranges; missing non-system users may hide collisions seen in real deployments.
- **Study notes:** For this scenario, key question is whether new user creation touches subordinate ID files when none are configured.

### `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/shadow`
- **Purpose:** Password-aging/authentication shadow fixture paired with `passwd`.
- **Important symbols/config:**
  - `root` has empty password field; most system users have `*` (locked).
  - `Debian-exim` uses `!` (explicitly disabled login).
  - Uniform aging policy values (`0:99999:7`) across entries.
- **Dependencies:** Must match usernames in `passwd`; parsed by shadow utilities during account operations.
- **Integration role:** Keeps account auth state deterministic and mostly non-login, reducing unrelated auth-path effects in the subid test.
- **Risks:** Empty root password is test-only behavior and unsafe outside isolated harnesses; passwd/shadow mismatch would invalidate fixture.
- **Study notes:** Not central to subgid allocation, but required for complete account DB consistency in integration-style tests.

### `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/subgid`
- **Purpose:** Explicitly empty subordinate GID allocation file for this test case.
- **Important symbols/config:** No entries at all.
- **Dependencies:** Read by `useradd`/subid management code paths if subgid handling is enabled.
- **Integration role:** Core condition for “no_subgid” scenario; validates behavior when subordinate group ID mapping is absent/unconfigured.
- **Risks:** Ambiguity between “file exists but empty” vs “file missing” behavior; test must ensure which condition is intended.
- **Study notes:** Check whether assertions expect: no subgid allocation, warning emission, or hard failure.

### `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/subuid`
- **Purpose:** Explicitly empty subordinate UID allocation file, likely paired control with empty `subgid`.
- **Important symbols/config:** No entries.
- **Dependencies:** Used by subordinate ID allocation logic in account creation tooling.
- **Integration role:** Ensures test starts from zero subordinate-ID assignments.
- **Risks:** If test is only about subgid, empty `subuid` could still affect behavior (shared subid policy paths), so assertions should isolate expected effects carefully.
- **Study notes:** Confirm whether harness enables/uses subordinate UID and GID independently or through coupled configuration flags.

