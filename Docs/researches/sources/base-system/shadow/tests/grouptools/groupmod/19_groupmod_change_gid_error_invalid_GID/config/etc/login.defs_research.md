# Research: sources/base-system/shadow/tests/grouptools/groupmod/19_groupmod_change_gid_error_invalid_GID/config/etc/login.defs

Source group: `group-006233-fb7ad3f4d51f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Fixture group database for a `groupmod` negative test (`change_gid_error_invalid_GID` inferred from path). It provides baseline groups and GIDs before attempting an invalid GID change.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `tty`, etc.) with low numeric GIDs.
  - `users:x:100:` aligns with `GID_MIN` behavior in `login.defs`.
  - `nogroup:x:65534:` captures high reserved-style GID.
  - Test-specific target likely `foo:x:1000:` (non-system, easy to manipulate in tests).
- **Dependencies**:
  - Must stay consistent with `gshadow` entries (same group names).
  - Interacts with `passwd` primary GIDs when validating collision/invalid-target behavior.
- **Integration role**: Primary input file `groupmod` edits/validates; expected failure paths should leave it unchanged.
- **Risks**:
  - Any mismatch with `gshadow` can cause failures unrelated to invalid GID logic.
  - Duplicate or malformed GID/name lines would confound test intent.
- **Study notes**: Track whether the invalid GID case is lexical invalidity, range violation, or reserved/conflicting value; this fixture alone suggests boundary/collision checks are plausible.

### `config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture ensuring group security metadata exists for every group in `group`.
- **Important symbols/config**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating password field placeholder behavior variation.
  - Includes `foo:*::` matching the test group in `group`.
- **Dependencies**:
  - Name-for-name synchronization with `group` is required by shadow tools.
  - Used by group-management tools during updates/consistency checks.
- **Integration role**: Prevents test failures caused by missing shadow-group state; enables `groupmod` path to exercise intended validation.
- **Risks**:
  - Drift from `group` (missing or extra names) can trigger integrity errors instead of invalid-GID errors.
- **Study notes**: In negative `groupmod` tests, verify both `group` and `gshadow` remain unchanged after failure.

### `config/etc/login.defs`
- **Purpose**: Global policy fixture read by shadow utilities; sets UID/GID ranges and behavior toggles that can affect `groupmod` validation.
- **Important symbols/config**:
  - `GID_MIN 100`, `GID_MAX 60000` are key for valid-range checks.
  - `UID_MIN/UID_MAX` present but secondary for this group-focused case.
  - Other defaults (`MAIL_DIR`, `USERGROUPS_ENAB`, logging flags) mostly incidental here.
- **Dependencies**:
  - Parsed by shadow tools; behavior may differ if command-line options override defaults.
- **Integration role**: Provides deterministic range policy so “invalid GID” semantics are reproducible.
- **Risks**:
  - If the invalid test value is outside `[100,60000]`, failure could be range-driven; if inside, test is likely targeting format/collision semantics.
  - Changing these bounds can silently alter expected outcomes.
- **Study notes**: Correlate expected test failure reason with this file first; it is the most likely policy source affecting GID acceptance.

### `config/etc/passwd`
- **Purpose**: User account fixture used for consistency checks when group data is manipulated.
- **Important symbols/config**:
  - Contains only system/service users plus `Debian-exim`; no `foo` user entry.
  - Primary GIDs map to many groups in `group` (`www-data:33`, `games:60`, etc.).
  - `nobody` uses `65534`, aligned with `nogroup`.
- **Dependencies**:
  - Coupled with `shadow` for account security metadata.
  - Coupled with `group` via primary GID references.
- **Integration role**: Lets `groupmod`/validation logic detect impacts of GID changes on existing account mappings.
- **Risks**:
  - If a target GID collides with in-use primary GIDs, failure reason may shift from “invalid format/range” to “in-use/conflict” depending on tool semantics.
- **Study notes**: Because no user has GID `1000`, `foo` appears isolated from primary-group use in this fixture.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication companion for `passwd`; included to make the test environment look like a complete `/etc` account set.
- **Important symbols/config**:
  - `root` has a hash; most service users are locked with `*`; `Debian-exim` uses `!`.
  - Aging fields are populated (`:12977:0:99999:7:::` style), matching typical shadow format.
- **Dependencies**:
  - Must stay aligned with usernames in `passwd`.
- **Integration role**: Mostly environmental completeness; not directly central to `groupmod` GID validation.
- **Risks**:
  - Username mismatch with `passwd` would cause unrelated account database integrity errors.
- **Study notes**: For this specific groupmod negative case, treat `shadow` as supporting fixture unless test harness explicitly verifies full NSS-style consistency post-command.

