# Research: sources/base-system/shadow/tests/failures/grpunconv/01_grpunconv_group_rename_failure/config/etc/login.defs

Source group: `group-005360-8200f20622b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for a `grpunconv` failure scenario (`group_rename_failure` case).
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `tty`, etc.) with expected low GIDs.
  - `foo:x:1000:foo` is the key non-system test group/member tuple (GID 1000, member `foo`).
  - `nogroup:x:65534:` and service groups (`Debian-exim`, `crontab`) broaden coverage.
- **Dependencies**:
  - Must align with `gshadow` by group name.
  - GIDs should align with `passwd` primary group IDs (notably `foo:1000`, `Debian-exim:102`).
- **Integration role**: Baseline input read/rewritten by shadow group tools during `grpunconv` path testing.
- **Risks**:
  - Any group-name drift vs `gshadow` can turn this into a different failure mode than intended.
  - Member list semantics (`foo` membership + primary GID) can mask bugs if assertions are too loose.
- **Study notes**: Focus on whether test assertions validate both content and write/rename behavior, not just exit status.

### `config/etc/gshadow`
- **Purpose**: Secure group database companion to `group`; used as source during group shadow/unshadow operations.
- **Important symbols/config**:
  - One entry per group, mostly `*` locked group passwords.
  - `crontab:x::` and `Debian-exim:x::` use explicit `x` placeholder.
  - `foo:*::foo` mirrors `group` membership for user `foo`.
- **Dependencies**:
  - Strict one-to-one name correspondence with `group`.
  - Parsed jointly by shadow utilities; format correctness is critical.
- **Integration role**: Provides the shadow-side state `grpunconv` consumes when producing/updating `group`.
- **Risks**:
  - Mismatch in names/membership vs `group` can cause parse or semantic failure unrelated to rename-failure target.
- **Study notes**: Verify tests distinguish “I/O/rename failure” from “data inconsistency failure.”

### `config/etc/login.defs`
- **Purpose**: Global shadow/login defaults fixture, ensuring deterministic policy environment during tests.
- **Important symbols/config**:
  - Identity ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - Behavior flags: `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, logging toggles.
- **Dependencies**:
  - Read by multiple shadow tools; some settings may be irrelevant to `grpunconv` but still loaded.
- **Integration role**: Prevents host-environment leakage by pinning expected defaults in fixture config.
- **Risks**:
  - Large config surface can hide which keys are actually material to this test.
  - PAM-obsoleted options are present as comments; low runtime risk but can confuse scope.
- **Study notes**: For this case, treat `login.defs` as environment stabilization unless code path explicitly consults it.

### `config/etc/passwd`
- **Purpose**: User account database fixture paired with group data.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` anchors non-system user/group mapping.
  - Service/system identities (`Debian-exim`, `www-data`, etc.) provide realistic matrix.
- **Dependencies**:
  - Primary GIDs should resolve in `group` (`foo`→1000, `Debian-exim`→102).
  - Username references may appear in group membership lists.
- **Integration role**: Supplies user-side consistency context for group conversion tooling.
- **Risks**:
  - Broken UID/GID cross-links could create side failures that obscure the rename-failure objective.
- **Study notes**: Check whether the failing test validates only group file operations or also cross-file referential integrity.

### `config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `passwd`.
- **Important symbols/config**:
  - Locked service accounts (`*` / `!`) and one hashed root password entry.
  - Aging fields are populated consistently (`:12977:0:99999:7:::` pattern).
- **Dependencies**:
  - One-to-one username mapping with `passwd`.
  - Mostly orthogonal to `grpunconv`, but often loaded in shared account-management test setups.
- **Integration role**: Completes realistic `/etc` identity state so tests run against coherent account files.
- **Risks**:
  - If fixture parsers touch all account files, malformed shadow lines could fail early and hide target behavior.
- **Study notes**: Likely non-primary for this specific failure; still useful for ensuring full-stack parser compatibility.

