# Research: sources/base-system/shadow/tests/failures/chgpasswd/02_chgpasswd-e_open_gshadow_failure/config/etc/login.defs

Source group: `group-005194-bf761dddf9aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Defines group database fixture for this `chgpasswd` failure test case (`02_chgpasswd-e_open_gshadow_failure`), including system groups and one regular test group `foo`.

**Important symbols / configuration**
- Standard `/etc/group` format: `group_name:passwd_placeholder:gid:members`.
- `foo:x:1000:` aligns with a regular user/group ID range.
- Includes many Debian-like system groups (`root`, `tty`, `sudo`, `shadow`, `nogroup`, etc.) to mimic realistic baseline state.

**Dependencies**
- Must stay consistent with [`config/etc/passwd`] (user primary GIDs) and [`config/etc/gshadow`] (group-name parity).
- `foo` group must match `foo` user fixture for coherent account state.

**Integration role**
- Provides non-secret group metadata consumed alongside `gshadow` when `chgpasswd -e` touches account/group credential state.
- Supports reproducing failure paths where secure group handling (`gshadow`) is expected to fail to open.

**Risks**
- Group-name drift between `group` and `gshadow` can introduce unrelated failures.
- GID mismatches with `passwd` could mask the targeted `open_gshadow` failure.

**Study notes**
- Verify one-to-one group name coverage against `gshadow`.
- Confirm that `foo` and service users keep deterministic IDs for stable test behavior.

---

## `config/etc/gshadow`
**Purpose**
- Secure group shadow fixture paired with `/etc/group`, used for operations requiring protected group password/admin/member fields.

**Important symbols / configuration**
- Format: `group_name:encrypted_or_marker:admins:members`.
- Most entries use `*` (locked/no group password).
- `crontab:x::` and `Debian-exim:x::` differ from `*`, likely intentional coverage for non-locked markers.
- `foo:*::` mirrors the test user/group.

**Dependencies**
- Must align by group name with [`config/etc/group`].
- Read/open behavior is central to this scenario name (`open_gshadow_failure`).

**Integration role**
- Primary file implicated by this failure case: test harness likely induces inability to open/read/write this file and expects `chgpasswd -e` error handling.
- Acts as the secure counterpart whose accessibility gates successful group credential updates.

**Risks**
- If this file is accidentally readable/writable when test expects failure, case may false-negative.
- Unexpected parser assumptions around `x` vs `*` markers can create cross-version fragility.

**Study notes**
- Confirm whether harness failure is permission-based, path-based, or lock-based.
- Validate expected error code/message specifically ties to `gshadow` open failure, not format issues.

---

## `config/etc/login.defs`
**Purpose**
- Global shadow-suite policy fixture controlling defaults and behavior for login/account utilities during tests.

**Important symbols / configuration**
- Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- UID/GID ranges: `UID_MIN 1000`, `GID_MIN 100`.
- Operational defaults: `ENV_PATH`, `ENV_SUPATH`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `USERGROUPS_ENAB yes`.
- Logging toggles (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`, etc.) emulate normal distro settings.

**Dependencies**
- Consumed by multiple shadow tools (not only `chgpasswd`), so it stabilizes shared behavior across tests.
- Interacts indirectly with account files (`passwd`, `shadow`, `group`, `gshadow`) through utility defaults.

**Integration role**
- Provides realistic baseline config so failure under test is attributed to `gshadow` open path, not missing policy definitions.
- Helps avoid noisy warnings from absent mandatory-ish defaults.

**Risks**
- Tool-version differences in `login.defs` key handling can cause non-target warnings/errors.
- Overly broad defaults may hide assumptions if test intends minimal config semantics.

**Study notes**
- For debugging, check whether `chgpasswd -e` reads any keys here in this code path.
- Keep file stable unless a test explicitly targets config parsing behavior.

---

## `config/etc/passwd`
**Purpose**
- User account fixture with system users plus regular test user `foo`.

**Important symbols / configuration**
- Standard format: `user:x:uid:gid:gecos:home:shell`.
- `foo:x:1000:1000::/nonexistent:/bin/sh` is the principal mutable account candidate.
- Service accounts mirror Debian-like defaults (`daemon`, `www-data`, `Debian-exim`, etc.).

**Dependencies**
- Primary GIDs must exist in [`config/etc/group`].
- Usernames should map to [`config/etc/shadow`] entries for password data.

**Integration role**
- Supplies account namespace for `chgpasswd` input resolution.
- Ensures test case can target a non-system user while retaining realistic surrounding accounts.

**Risks**
- Missing shadow counterpart for any user can trigger unrelated validation failures.
- Nonexistent homes/shell choices are fine for this test type but could affect other tools if reused.

**Study notes**
- Confirm `foo` is the user referenced by the specific test input (outside this snippet).
- Keep UID/GID and name parity with group/shadow fixtures tightly synchronized.

---

## `config/etc/shadow`
**Purpose**
- Password hash and aging fixture for users, paired with `/etc/passwd`.

**Important symbols / configuration**
- Format: `user:hash_or_marker:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an MD5-style hash (`$1$...`), most system users are locked with `*`.
- `Debian-exim` and `foo` use `!` (locked login), useful for testing pre-encrypted password update paths (`-e`).

**Dependencies**
- One entry per `passwd` user; name parity is required.
- Behavior may be affected by defaults in [`config/etc/login.defs`] (aging expectations).

**Integration role**
- Target data store for `chgpasswd -e` user password updates.
- In this failure scenario, shadow updates may be blocked/aborted due to inability to open `gshadow`, depending on transaction/order logic.

**Risks**
- Hash marker semantics (`*` vs `!`) can vary in edge behavior across tools.
- If transaction rollback is buggy, partial updates to `shadow` could occur despite `gshadow` open failure.

**Study notes**
- Key verification point: atomicity/consistency when one of paired secure files (`shadow`/`gshadow`) is unavailable.
- Capture expected before/after state for `foo` to validate no partial writes in failure path.

