# Research: sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config/etc/gshadow

Source group: `group-006671-dcef27a329f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config/etc/group`
- **Purpose**: Test fixture for initial `/etc/group` state before `newusers` runs in scenario `19_update_keep-old-home`.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - `foo:x:65535:foo` uses max-like boundary GID (`65535`) and includes member `foo`.
  - Uses `x` in password field, implying shadowed group passwords via `/etc/gshadow`.
- **Dependencies**: Must align with `/etc/gshadow` and user primary GIDs in `/etc/passwd`.
- **Integration role**: Provides group namespace and membership baseline that `newusers` may update or preserve.
- **Risks/edge cases**:
  - High GID `65535` can expose boundary handling bugs.
  - Membership/group definitions can drift if matching `gshadow` entries are missing.
- **Study notes**: Compare `foo` here with `foo` in passwd/shadow to see whether test targets update/consistency behavior.

### FILE: `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config/etc/gshadow`
- **Purpose**: Shadow-group fixture for the same test environment.
- **Important symbols/config**:
  - Most entries are `group:*::` (no usable group password).
  - `crontab` and `Debian-exim` use `x` in password slot.
  - No `foo` entry appears, despite `foo` existing in `/etc/group`.
- **Dependencies**: Paired logically with `/etc/group`; tooling may expect one-to-one group coverage.
- **Integration role**: Controls secure group-password/admin/member metadata for group operations during test.
- **Risks/edge cases**:
  - Missing `foo` line may be intentional for repair/update-path testing, or could trigger consistency warnings/errors depending on code path.
- **Study notes**: Check whether `newusers` or helper utilities auto-create/fix absent gshadow records.

### FILE: `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config/etc/passwd`
- **Purpose**: Baseline account database fixture for `newusers` update behavior.
- **Important symbols/config**:
  - Typical system/service accounts plus `foo`.
  - `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh`:
    - UID/GID both `65535` (boundary value),
    - empty home field,
    - login shell `/bin/sh`.
  - `nobody` at `65534`, `Debian-exim` at `102` with `/bin/false`.
- **Dependencies**: Must map to groups in `/etc/group`; password hashes/status live in `/etc/shadow`.
- **Integration role**: Defines preexisting users `newusers` may modify; especially relevant for “keep old home” semantics.
- **Risks/edge cases**:
  - Empty home directory field for `foo` is likely a key trigger for update logic.
  - Boundary UID/GID can reveal overflow/validation assumptions.
- **Study notes**: Correlate `foo` record with incoming `newusers` input to see if home should remain unchanged or be set.

### FILE: `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - System accounts mostly locked (`*`), `Debian-exim` explicitly locked (`!`).
  - `root` has empty password field (`root::...`).
  - `foo` has a hash-like value `eKzSSVkXDoVUM` and standard aging fields.
- **Dependencies**: Username set should match `/etc/passwd`; account lock semantics interact with login/auth tooling.
- **Integration role**: Supplies account security state while `newusers` updates user metadata.
- **Risks/edge cases**:
  - Empty root password field may only be safe in isolated test fixtures.
  - Legacy/short hash format for `foo` may exercise compatibility code paths.
- **Study notes**: Validate whether test expectations concern only home-directory updates or also password-field preservation for existing users.

