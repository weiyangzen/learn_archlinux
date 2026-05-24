# Research: sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/config/etc/gshadow

Source group: `group-005074-f7e83b1725b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/config/etc/group`

**Purpose**
- Fixture for `/etc/group` state in a `pwconv`-focused test case (`16_pwconv_copy_passwd`).

**Important symbols/configuration**
- Standard `name:passwd:GID:members` format.
- `users:x:100:foo` ties user `foo` to supplementary group `users`.
- `foo:$1$foogroupPassword:1000:` defines a private group for `foo` with a **non-`x` group password field** (legacy/edge-case style).

**Dependencies**
- Must stay UID/GID-consistent with `passwd` (`foo` has GID `1000`).
- Paired with `gshadow` for group password semantics.

**Integration role**
- Provides baseline group DB while convtools operate on account/password conversion.
- Likely used to ensure user password conversion (`passwd` -> `shadow`) does not break group mappings.

**Risks**
- Unusual hashed value in group password field may trigger parser/path differences across implementations.
- Missing corresponding `foo` entry in `gshadow` creates intentional inconsistency; brittle if test assumptions change.

**Study notes**
- This file appears to model mixed legacy group-password data plus modern shadow-group setup.

---

### FILE: `sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/config/etc/gshadow`

**Purpose**
- Fixture for `/etc/gshadow` alongside the same conversion scenario.

**Important symbols/configuration**
- `name:passwd:admins:members` format.
- Most groups are `*` (non-usable password); `crontab` and `Debian-exim` use `x`.
- No `foo` group entry, despite `foo` existing in `group`.

**Dependencies**
- Intended companion to `group`; entry alignment matters for tools that sync/validate both files.

**Integration role**
- Establishes pre-conversion shadow-group state.
- Supports checking whether `pwconv` scope is limited (user password conversion only), leaving group-shadow quirks unchanged.

**Risks**
- `group`/`gshadow` mismatch (`foo` absent here) can cause failures in strict consistency checks or future test harness updates.

**Study notes**
- The omission of `foo` is likely deliberate to keep this test focused on passwd/shadow behavior, not grpconv reconciliation.

---

### FILE: `sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/config/etc/passwd`

**Purpose**
- Input user database for testing `pwconv` behavior.

**Important symbols/configuration**
- Standard `name:passwd:UID:GID:GECOS:home:shell`.
- Most system users have `x` placeholder.
- `foo:$1$foogroupPassword:1000:1000:::/bin/false` is the key edge case: password hash is in `/etc/passwd` directly (legacy style), not placeholder `x`.

**Dependencies**
- Must align with `shadow` entry for `foo`.
- GID `1000` depends on `group`’s `foo` group.

**Integration role**
- Primary source from which `pwconv` should copy password hashes into `/etc/shadow`.
- This fixture likely validates that `foo`’s hash is migrated from passwd to shadow.

**Risks**
- If conversion logic is strict about hash formats or existing shadow tokens, migration may be skipped or misapplied.
- Real-looking hash literals in fixtures can confuse readers as “live creds” (they are test data).

**Study notes**
- Test naming strongly suggests expected transition: `foo` password field in passwd becomes `x`, with hash moved to shadow.

---

### FILE: `sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/config/etc/shadow`

**Purpose**
- Pre-conversion shadow database state used with the passwd fixture.

**Important symbols/configuration**
- Standard `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `foo:*:12977:0:99999:7:::` currently has `*` (locked/no password hash), creating a mismatch with passwd’s hashed `foo` entry.
- `Debian-exim:!` indicates locked account style distinct from `*`.

**Dependencies**
- Consumed together with `/etc/passwd`; `pwconv` should reconcile password source of truth.
- Date/policy fields (`12977`, `0:99999:7`) give default aging context.

**Integration role**
- Target file expected to receive migrated hash for `foo` during conversion.
- Helps verify tool behavior when a shadow entry exists but lacks usable hash.

**Risks**
- Different tools interpret `*`/`!` semantics differently; regression risk if logic treats them equivalently.
- Aging fields may be preserved or rewritten depending on implementation; tests can become version-sensitive.

**Study notes**
- The core test signal is the passwd/shadow contradiction for `foo`; this file encodes the “before” state for copy/migration validation.

