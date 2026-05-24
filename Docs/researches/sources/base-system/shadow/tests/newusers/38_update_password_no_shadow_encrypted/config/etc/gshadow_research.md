# Research: sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/config/etc/gshadow

Source group: `group-006740-e4a9c5afc3e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/config/etc/group`

**Purpose**
- Baseline `/etc/group` fixture for the test case; defines system groups plus a target test group.

**Important symbols/configuration**
- Standard `name:x:GID:members` format.
- `foo:x:65535:foo` is the key test entry:
  - Group name/user membership is `foo`.
  - GID `65535` is an edge-value choice.

**Dependencies**
- Must align with `/etc/passwd` primary/secondary group IDs.
- Compared against `/etc/gshadow` for group-shadow consistency checks.

**Integration role**
- Provides group-side identity state while `newusers` mutates account/password data.
- Helps verify that password-update logic does not corrupt unrelated group records.

**Risks**
- `foo` exists here but not in `gshadow`, creating intentional inconsistency that may trigger strict validation paths.
- High GID (`65535`) may expose boundary-handling assumptions.

**Study notes**
- Check whether test expects automatic `gshadow` repair, tolerance, or failure on mismatch.
- Watch for tools that normalize/sort group files and accidentally change fixture semantics.

---

## FILE: `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/config/etc/gshadow`

**Purpose**
- Group-shadow fixture paired with `/etc/group`, mostly locked (`*`) entries.

**Important symbols/configuration**
- Format: `group:password:admins:members`.
- Most groups use `*` (no direct group password use).
- `crontab` and `Debian-exim` use `x`.
- No `foo` entry, despite `foo` existing in `/etc/group`.

**Dependencies**
- Consumed with `/etc/group` by shadow/group management code.
- Consistency expectations depend on test harness and `newusers` behavior.

**Integration role**
- Introduces a deliberate desync with `/etc/group` to test robustness during password updates in a non-ideal system state.

**Risks**
- Missing `foo` can cause validation failures or side effects if code assumes one-to-one group/gshadow entries.
- Mixed `*` vs `x` may exercise parsing branches differently.

**Study notes**
- Confirm whether this test is specifically about user password update resilience under partially inconsistent group shadow metadata.

---

## FILE: `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/config/etc/passwd`

**Purpose**
- Main user database fixture; critical for this case because target user password is stored in `passwd` (encrypted) instead of `shadow`.

**Important symbols/configuration**
- Format: `user:passwd:UID:GID:GECOS:home:shell`.
- Most system users have `x` (shadow indirection).
- Key entry: `foo:eKzSSVkXDoVUM:65535:65535:...`
  - Encrypted hash is directly in `/etc/passwd`.
  - No home directory path (empty field before shell).
  - UID/GID both `65535` (boundary-like value).
- `Debian-exim` shell is `/bin/false` (service account style).

**Dependencies**
- Cross-referenced with `/etc/shadow`; notably `foo` has no shadow record.
- Group linkage depends on `/etc/group` entry for GID `65535`.

**Integration role**
- Core precondition for “no shadow entry + encrypted passwd field” update scenario in `newusers`.
- Lets test verify migration/update behavior when legacy-style password storage is present.

**Risks**
- UID/GID `65535` and missing home may trip validators not focused on password update semantics.
- Direct hash in passwd can be overwritten incorrectly if code assumes `x` always.

**Study notes**
- Inspect expected post-state: whether hash stays in passwd, moves to shadow, or is replaced with `x`.

---

## FILE: `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/config/etc/shadow`

**Purpose**
- Shadow fixture intentionally missing the target user to exercise fallback/update behavior.

**Important symbols/configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- System entries mostly `*`; `Debian-exim` uses `!` (locked).
- `root` has empty password field.
- No `foo` entry, which is the defining condition for this test.

**Dependencies**
- Used with `/etc/passwd` to determine where password data currently lives.
- `newusers` logic decides whether to create/update shadow entries or operate in passwd.

**Integration role**
- Represents “shadow-enabled system with a missing per-user shadow record,” combined with encrypted passwd hash for `foo`.

**Risks**
- Missing `foo` may produce divergent behavior across code paths: create shadow line, fail, or keep passwd hash.
- Empty root hash and mixed lock markers (`*`, `!`, empty) may affect broad parser assumptions if not isolated.

**Study notes**
- Key assertion target is how `newusers` handles absent shadow record for an existing user with encrypted passwd-field password.

