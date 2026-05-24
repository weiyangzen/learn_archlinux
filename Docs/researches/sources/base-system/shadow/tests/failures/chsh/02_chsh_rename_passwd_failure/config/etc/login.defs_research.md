# Research: sources/base-system/shadow/tests/failures/chsh/02_chsh_rename_passwd_failure/config/etc/login.defs

Source group: `group-005221-51ad6ec28a62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`  
**Purpose**  
Fixture group database for the `chsh` failure test case `02_chsh_rename_passwd_failure`.

**Important symbols/config**  
- Standard system groups plus test/user-relevant entries:
  - `foo:x:1000:` (primary group for test user)
  - `users:x:100:`, `nogroup:x:65534:`
- Numeric GIDs align with `passwd` (`foo` uses GID `1000`).

**Dependencies**  
- Must stay consistent with `gshadow` group names.
- Must match `passwd` primary GIDs for account integrity checks in shadow utilities.

**Integration role**  
- Provides baseline group context so the test isolates passwd-rename failure behavior rather than unrelated account/group lookup failures.

**Risks**  
- Any mismatch with `gshadow`/`passwd` can cause failures unrelated to the intended rename-path failure.
- Reordering/removing `foo` could invalidate the scenario.

**Study notes**  
- `foo` is explicitly modeled as a normal UID/GID 1000 user, indicating a non-root path test.

---

### `config/etc/gshadow`  
**Purpose**  
Shadow group counterpart to `group` for the same failure fixture.

**Important symbols/config**  
- Mirrors group names from `group`.
- Most entries locked with `*`; `crontab` and `Debian-exim` use `x`.
- `foo:*::` exists and matches `group`.

**Dependencies**  
- Name-level consistency with `group` is required.
- Consumed by shadow tools that parse secure group state.

**Integration role**  
- Ensures secure-group file presence/consistency during `chsh` execution path in test environment.

**Risks**  
- Drift from `group` can trigger parse/consistency errors masking rename-failure assertions.

**Study notes**  
- No group admins/members are defined; this keeps fixture minimal and focused.

---

### `config/etc/login.defs`  
**Purpose**  
Global shadow suite defaults included in fixture environment.

**Important symbols/config**  
- Path/env: `ENV_SUPATH`, `ENV_PATH`
- Auth/logging defaults: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`
- UID/GID ranges: `UID_MIN 1000`, `GID_MIN 100`
- User behavior knobs: `CHFN_RESTRICT rwh`, `DEFAULT_HOME yes`, `USERGROUPS_ENAB yes`
- Password aging defaults (`PASS_MAX_DAYS`, etc.)
- `CHSH_AUTH` is only present in obsoleted/commented block (not active).

**Dependencies**  
- Parsed by shadow utilities; behavior may be partly superseded by PAM as comments note.
- Interacts with account files (`passwd`, `shadow`) indirectly through utility defaults.

**Integration role**  
- Provides realistic distro-like baseline config so test runs in normal policy context, not an empty/minimal config.

**Risks**  
- If parser behavior changes for legacy keys/comments, tests may become environment-sensitive.
- PAM-vs-login.defs precedence can make assumptions brittle across platforms.

**Study notes**  
- This file is broad; for this specific test, it likely serves stability/realism more than direct rename-failure triggering.

---

### `config/etc/passwd`  
**Purpose**  
Primary account database under test for `chsh` rename-failure scenario.

**Important symbols/config**  
- Test principal: `foo:abc:1000:1000::/nonexistent:/bin/sh`
- System/service accounts included to emulate real `/etc/passwd`.
- `foo` shell is `/bin/sh` (expected target for `chsh` mutation tests).

**Dependencies**  
- UID/GID consistency with `group`.
- Username consistency with `shadow`.
- `chsh` writes here (or temp + rename), so this is the key failure target implied by case name.

**Integration role**  
- Central mutable file for the scenario: test likely forces failure on passwd file rename phase.

**Risks**  
- `foo` has password field `abc` here while `shadow` has `!` for `foo`; this intentional inconsistency can affect auth paths depending on build/runtime policy.
- Home `/nonexistent` can influence behavior in edge flows, though usually not shell-change core path.

**Study notes**  
- If validating atomicity, compare pre/post content of this file and companion files after induced failure.

---

### `config/etc/shadow`  
**Purpose**  
Secure password database paired with `passwd` for the fixture.

**Important symbols/config**  
- `foo:!:12977:0:99999:7:::` (locked password)
- `Debian-exim:!` also locked; many system users `*`.
- Root has hashed password; others mostly disabled/locked.

**Dependencies**  
- Username alignment with `passwd`.
- Parsed by auth/account management code paths in shadow tools.

**Integration role**  
- Supports realistic account state while `chsh` test targets passwd update/rename behavior.
- May influence whether authentication prompts/success paths are reachable for `foo`.

**Risks**  
- `foo` locked in `shadow` vs `abc` in `passwd` can produce mode-dependent auth behavior (shadow-enabled vs legacy passwd lookup).
- If test assumes specific auth backend precedence, portability risk exists.

**Study notes**  
- The lock marker `!` suggests this fixture is likely focused on file-operation failure semantics, not successful interactive authentication.

