# Research: sources/base-system/shadow/tests/failures/usermod/17_usermod_-v_rename_subuid_failure/config/etc/login.defs

Source group: `group-005649-0b8238c7e283`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Fixture group database for a shadow `usermod` failure test case (`17_usermod_-v_rename_subuid_failure`).
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, etc.) plus `foo:x:1000:`.
  - `foo` group GID `1000` aligns with user `foo` primary GID in `passwd`.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs.
  - Paired with `gshadow` entries for same group names.
- **Integration role**:
  - Provides baseline group state while `usermod` rename logic is exercised.
- **Risks**:
  - Any mismatch with `passwd`/`gshadow` can cause unrelated failures, masking subuid/subgid rename behavior.
- **Study notes**:
  - Presence of `foo` as regular user/group suggests rename target account is likely `foo`.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture matching `group`.
- **Important symbols/config**:
  - Most entries are locked (`*`), while `foo:!::` indicates disabled group password.
  - Includes `crontab` and `Debian-exim` with `x` marker.
- **Dependencies**:
  - Group-name parity with `group` is required.
- **Integration role**:
  - Ensures shadow tools can load/write group security metadata during account rename attempts.
- **Risks**:
  - Divergence from `group` can trigger validation errors unrelated to the intended failure path.
- **Study notes**:
  - No explicit administrators/members listed; test isolates rename/subid behavior from membership complexity.

### `config/etc/login.defs`
- **Purpose**: Shadow utility behavior configuration fixture.
- **Important symbols/config**:
  - `UID_MIN 1000`, `GID_MIN 100` define regular account ranges.
  - `MAIL_DIR /var/mail`, `USERGROUPS_ENAB yes`, password aging defaults present.
  - Mostly Debian-style defaults; many PAM-obsoleted options commented.
- **Dependencies**:
  - Consumed by `usermod`/`useradd` family for policy defaults and some operational behavior.
- **Integration role**:
  - Provides deterministic policy context so failure attribution stays on rename/subuid handling.
- **Risks**:
  - Changes to parsing/default behavior across shadow versions may alter side-effects even if core rename logic is unchanged.
- **Study notes**:
  - Nothing here directly defines subuid/subgid ranges; those come from separate files (`subuid`, `subgid`).

### `config/etc/passwd`
- **Purpose**: Primary account database fixture.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/sh` is the key non-system account.
  - System users and expected Debian-like service accounts are present.
- **Dependencies**:
  - Must align with `shadow` for usernames and account status.
  - Primary GID `1000` must exist in `group`.
- **Integration role**:
  - Likely source user entry for `usermod -v` rename test flow.
- **Risks**:
  - If account naming/IDs drift from companion files, failure may occur before subuid rename code path.
- **Study notes**:
  - Single normal user keeps fixture minimal and focused.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication state for `passwd` users.
- **Important symbols/config**:
  - `foo:!:` and `Debian-exim:!:` are locked.
  - Most system users have `*` and common aging values (`12977:0:99999:7`).
- **Dependencies**:
  - Username parity with `passwd` required.
- **Integration role**:
  - Allows shadow tools to operate on complete account metadata during rename attempts.
- **Risks**:
  - Inconsistent user sets or malformed fields can produce generic account DB errors that obscure subid-specific failure intent.
- **Study notes**:
  - Locked `foo` indicates login capability is not part of this test’s concern.

### `config/etc/subgid`
- **Purpose**: Subordinate GID mapping fixture.
- **Important symbols/config**:
  - File is empty.
- **Dependencies**:
  - `usermod` subid rename logic may read this file if `-w`/subgid handling is involved.
- **Integration role**:
  - Empty state likely used to force a specific edge path: rename operation encountering missing/absent subordinate ranges.
- **Risks**:
  - Ambiguity: empty can mean “no mappings” vs “setup missing expected data,” depending on test harness expectations.
- **Study notes**:
  - Combined with test name, this is probably part of provoking rename-related failure conditions.

### `config/etc/subuid`
- **Purpose**: Subordinate UID mapping fixture.
- **Important symbols/config**:
  - File is empty.
- **Dependencies**:
  - Directly relevant to `usermod -v` (subuid adjustments) and rename handling.
- **Integration role**:
  - Critical to this failure scenario: empty mapping likely contributes to `rename_subuid_failure` path.
- **Risks**:
  - If tool behavior changes to treat empty files as non-error/no-op, expected failure may disappear.
- **Study notes**:
  - To fully confirm intent, the corresponding test driver/assertion file is needed (not provided here).

