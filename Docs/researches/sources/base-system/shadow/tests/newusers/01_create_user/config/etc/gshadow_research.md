# Research: sources/base-system/shadow/tests/newusers/01_create_user/config/etc/gshadow

Source group: `group-006599-c36f84b4bef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/01_create_user/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for `shadow` `newusers` test case `01_create_user`; defines pre-existing groups before user creation is exercised.
- **Important symbols/configuration**:
  - Standard group line format: `name:x:GID:members`.
  - Mix of system groups (`root`, `daemon`, `tty`, `shadow`, etc.) and regular/admin groups (`users`, `sudo`).
  - Includes high/edge IDs like `nogroup` with `65534`.
  - Empty member lists for all groups in this fixture.
- **Dependencies**:
  - Must stay consistent with `/etc/gshadow` entries (same group names expected).
  - Primary GIDs referenced by `/etc/passwd` users must exist here.
- **Integration role**:
  - Provides deterministic group namespace so `newusers` behavior (new primary/supplementary groups) can be validated against known starting state.
- **Risks**:
  - Any drift vs `gshadow` or `passwd` can cause test failures unrelated to `newusers` logic.
  - Duplicate or reordered semantic-critical entries could affect brittle parsers/tests if they assume specific ordering.
- **Study notes**:
  - Verify one-to-one group-name parity with `gshadow`.
  - Track reserved/system GID ranges and collision risk when adding test users/groups.

## FILE: `sources/base-system/shadow/tests/newusers/01_create_user/config/etc/gshadow`

- **Purpose**: Baseline `/etc/gshadow` fixture paired with `/etc/group`; carries secure group password/admin/member metadata.
- **Important symbols/configuration**:
  - Format: `group:password:admins:members`.
  - Most groups use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field (placeholder indicating shadowed/managed state in this fixture context).
- **Dependencies**:
  - Group names should mirror `/etc/group` exactly.
  - Field semantics must remain parseable by shadow suite tools.
- **Integration role**:
  - Lets `newusers` tests validate account/group updates when both public (`group`) and shadow (`gshadow`) stores are present.
- **Risks**:
  - Name mismatch or missing entry relative to `/etc/group` can trigger consistency or update failures.
  - Ambiguity around `*` vs `x` usage may hide fixture intent if modified without test updates.
- **Study notes**:
  - Compare handling of `*`, `x`, and `!` markers across tools in the same test suite.
  - Confirm whether tests assert exact content or only structural validity.

## FILE: `sources/base-system/shadow/tests/newusers/01_create_user/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture describing existing users before `newusers` input is applied.
- **Important symbols/configuration**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - System/service users dominate (`daemon`, `www-data`, `Debian-exim`, etc.).
  - `nobody` uses UID/GID `65534`; `Debian-exim` shell is `/bin/false` (non-login).
  - Primary GIDs map into `/etc/group` (e.g., `www-data`→33, `gnats`→41).
- **Dependencies**:
  - Must align with `/etc/shadow` for user-name parity.
  - UID/GID references require corresponding group entries in `/etc/group`.
- **Integration role**:
  - Establishes a realistic pre-existing account set to test new account insertion and collision handling.
- **Risks**:
  - UID/GID collisions with new test users can invalidate test intent.
  - Username mismatch vs `/etc/shadow` can fail load/update paths before `newusers` logic is reached.
- **Study notes**:
  - Audit UID/GID occupancy before defining expected `newusers` outputs.
  - Pay attention to login shell/home patterns used for service accounts.

## FILE: `sources/base-system/shadow/tests/newusers/01_create_user/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture with password-aging/auth state for users defined in `/etc/passwd`.
- **Important symbols/configuration**:
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `*` indicates locked/non-authenticating entries for most system accounts.
  - `Debian-exim:!` explicitly disabled password.
  - `root` has empty password field (`root::...`) in fixture, with aging values populated.
- **Dependencies**:
  - Username set should mirror `/etc/passwd`.
  - Aging/auth markers must be accepted by `newusers`/shadow parser behavior under test.
- **Integration role**:
  - Enables testing of user creation/update in presence of existing shadow credentials and aging metadata.
- **Risks**:
  - Empty root password in fixture is sensitive semantics; accidental reuse outside tests would be unsafe.
  - Inconsistent last-change/aging fields may cause unexpected password-policy side effects in tests.
- **Study notes**:
  - Distinguish meanings of empty, `*`, and `!` password fields when interpreting expected outcomes.
  - Check whether tests assert exact aging numbers (`12977`, `12991`) or only structural correctness.

