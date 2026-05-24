# Research: sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID_and_GID/gshadow

Source group: `group-007279-cb2bd09b8fd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID_and_GID/group`
- **Purpose:** Group database fixture for a `useradd` test scenario with explicit UID/GID handling.
- **Important symbols/config:** Standard `/etc/group` format `name:passwd:GID:members`; includes `test1:x:4242:` as the pre-existing (or expected retained) primary group at GID `4242`.
- **Dependencies:** Parsed together with `passwd`, `shadow`, and `gshadow`; semantics depend on shadow-utils account/group lookup behavior.
- **Integration role:** Establishes authoritative GID namespace for the test; critical for validating group resolution when creating another user tied to GID `4242`.
- **Risks:** No `test2` group entry exists; if test intent expects auto-group creation for `test2`, this file enforces the opposite behavior. Fixture is distro-shaped (Debian-like baseline), so portability can be brittle.
- **Study notes:** Cross-check with `passwd` where both `test1` and `test2` use GID `4242`; this file is the source of truth proving shared primary group use.

### `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID_and_GID/gshadow`
- **Purpose:** Secure group database companion fixture for the same test case.
- **Important symbols/config:** `/etc/gshadow` format `name:passwd:admins:members`; most entries are locked with `*`, while `test1:!::` indicates locked password and no admins/members list.
- **Dependencies:** Must stay name-aligned with `group`; tooling may validate consistency between `group` and `gshadow`.
- **Integration role:** Confirms that introducing/using GID `4242` does not require a second secure-group entry for `test2`.
- **Risks:** `group`/`gshadow` drift can cause false failures unrelated to UID/GID logic. Different lock markers (`*`, `x`, `!`) may behave differently across parsers/tools.
- **Study notes:** Presence of `test1` only (not `test2`) reinforces “shared existing group” behavior under test.

### `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID_and_GID/passwd`
- **Purpose:** Account database fixture capturing explicit UID/GID assignment outcome.
- **Important symbols/config:** `/etc/passwd` format `name:passwd:UID:GID:gecos:home:shell`; both `test1` and `test2` are `UID=4242` and `GID=4242`.
- **Dependencies:** Semantic checks rely on coordination with `group` (GID existence) and `shadow` (auth aging fields).
- **Integration role:** Core evidence file for the test’s target behavior: `test2` being created (or expected) with specified identifiers matching `test1`.
- **Risks:** Duplicate UID (`test1`, `test2`) is unusual and policy-sensitive; behavior may differ if `useradd` flags/policies change (`non-unique UID` handling). Shell/home defaults can also vary by build config.
- **Study notes:** This fixture likely encodes acceptance of non-unique UID assignment; verify corresponding test command includes the non-unique allowance option.

### `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID_and_GID/shadow`
- **Purpose:** Secure password/aging fixture aligned with the `passwd` entries above.
- **Important symbols/config:** `/etc/shadow` format `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; `test1` and `test2` have `!` (locked) and `@TODAY@` placeholder for dynamic last-change day.
- **Dependencies:** Must align one-to-one with `passwd` usernames; placeholder substitution depends on the test harness.
- **Integration role:** Stabilizes time-sensitive fields so tests can compare deterministic output while still validating account creation state.
- **Risks:** If `@TODAY@` replacement is skipped or timezone/day-boundary handling is inconsistent, tests will fail nondeterministically. Mixed baseline entries (hashed root vs locked service users) can hide parser edge cases.
- **Study notes:** `@TODAY@` is the key normalization token; this file indicates the test checks creation date semantics in addition to UID/GID mapping.

