# Research: sources/base-system/shadow/tests/su/03/config/etc/gshadow

Source group: `group-006945-f17fe0e0d255`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/03/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for `shadow` `su` test case `03`; defines deterministic group database state.
- **Important symbols/config:** Standard system groups plus test-specific `myuser:x:424242:`. Group password field is `x` (delegated to `gshadow`).
- **Dependencies:** Must stay aligned with `passwd` primary GIDs and `gshadow` group names. `myuser` GID `424242` matches test users in `passwd`.
- **Integration role:** Supplies group resolution during `su`/PAM/NSS behavior checks (membership, primary-group lookup).
- **Risks:** Duplicate/odd IDs or missing matching `gshadow` entries would produce misleading test failures unrelated to `su` logic.
- **Study notes:** Mostly Debian-like baseline data; explicit high UID/GID (`424242`) is a likely sentinel for test assertions.

### `sources/base-system/shadow/tests/su/03/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same `su` test environment.
- **Important symbols/config:** Most entries use `*` (no usable group password). `crontab`, `Debian-exim`, `myuser` use `x` in password field.
- **Dependencies:** Names must mirror `/etc/group` exactly to avoid lookup divergence. `group` uses `x` -> `gshadow` is authoritative for group password/admin/member fields.
- **Integration role:** Enables tests that depend on shadow-group semantics rather than plain `/etc/group` only.
- **Risks:** Inconsistency with `/etc/group` can cause NSS/PAM edge failures; `x` vs `*` distinctions may affect password-based group access paths.
- **Study notes:** No explicit admins/members (`::`), so fixture focuses on existence/password-state, not membership lists.

### `sources/base-system/shadow/tests/su/03/config/etc/passwd`
- **Purpose:** User account fixture for `su` test case `03`.
- **Important symbols/config:** Includes normal system users plus `myuser` and `testsuite` at UID/GID `424242`. `testsuite` has empty password field in `passwd`; both test users have home `/home/` and empty shell field (`...:/home/:`).
- **Dependencies:** Primary GIDs must exist in `/etc/group` (`424242` does). Accounts expected to authenticate via `/etc/shadow` where available.
- **Integration role:** Defines principals used by test actions (`su` source/target identities, account validity, shell/home resolution behavior).
- **Risks:** `testsuite` missing from `/etc/shadow` and empty shell may intentionally trigger negative/edge paths; if accidental, could mask intended assertions.
- **Study notes:** Shared UID/GID between `myuser` and `testsuite` is unusual and likely deliberate for identity-collision or ownership-behavior testing.

### `sources/base-system/shadow/tests/su/03/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `passwd` for `su` testing.
- **Important symbols/config:** Real hashes present for `root` and `myuser` (MD5-crypt format `$1$...`), most system users locked with `*`, `Debian-exim` locked with `!`. Standard aging tuple pattern `:12977/12991:0:99999:7:::`.
- **Dependencies:** Usernames must match `/etc/passwd`; `myuser` does, `testsuite` is absent (not shadow-backed).
- **Integration role:** Drives password verification and account-lock behavior under `su`/PAM.
- **Risks:** Legacy MD5 hash format is weak (fine for fixtures, unsafe for real systems). Missing shadow entry (`testsuite`) can alter auth path and should be explicitly expected by tests.
- **Study notes:** Fixture clearly separates accounts with valid password auth (`root`, `myuser`) from locked/non-login accounts to exercise branch behavior.

