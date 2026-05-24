# Research: sources/base-system/shadow/tests/grouptools/groupmod/23_groupmod_change_gid_and_group_name_and_password/config/etc/login.defs

Source group: `group-006248-3a1b11c89f4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
Baseline `/etc/group` fixture for a `groupmod` test case (`23_groupmod_change_gid_and_group_name_and_password`).

**Important symbols/config**
- Standard 4-field group entries: `name:passwd_placeholder:gid:members`.
- Target fixture entry: `foo:x:1000:` is the mutable test group.
- System groups occupy low GIDs; regular range presence aligns with `login.defs` (`GID_MIN 100`, etc.).

**Dependencies**
- Paired with [`gshadow`](#configetcgshadow) for secure group metadata consistency.
- Linked to [`passwd`](#configetcpasswd) via primary GID references (notably user `foo` with GID `1000`).

**Integration role**
- Primary source `groupmod` edits for group name, GID, and (group) password marker propagation behavior.

**Risks**
- Any GID rename/change must remain synchronized with `passwd`/`gshadow`, or fixture becomes internally inconsistent.
- Empty member lists mean coverage is focused on identity metadata, not membership migration.

**Study notes**
- Track before/after of `foo` specifically; it is the likely assertion anchor.

---

## `config/etc/gshadow`
**Purpose**
Secure group database fixture for the same `groupmod` scenario.

**Important symbols/config**
- 4-field format: `name:encrypted_or_lock:admins:members`.
- `foo:*::` indicates locked/no usable group password initially.
- Most entries use `*`; `crontab` and `Debian-exim` use `x`.

**Dependencies**
- Must mirror group names in [`group`](#configetcgroup).
- `groupmod` name/password changes should be reflected here as well.

**Integration role**
- Verifies `groupmod` updates both public (`group`) and secure (`gshadow`) group records.

**Risks**
- Divergence from `/etc/group` names after rename is a common failure mode.
- Password-field semantics (`*`, `x`, hashed value) can cause assertion brittleness if test expects exact token form.

**Study notes**
- Check whether test asserts exact password token or only changed/non-empty state.

---

## `config/etc/login.defs`
**Purpose**
Policy/config baseline for shadow utilities in the test environment.

**Important symbols/config**
- `GID_MIN 100`, `GID_MAX 60000` define normal group ID range.
- `UID_MIN 1000`, `UID_MAX 60000` define normal user ID range.
- Other settings are mostly general auth/login behavior and likely incidental to this specific groupmod case.

**Dependencies**
- Consumed by shadow toolchain behavior; relevant mainly for validation/policy defaults during account/group operations.

**Integration role**
- Provides deterministic environment defaults so `groupmod` behavior is reproducible in tests.

**Risks**
- Changing range/policy values can alter pass/fail behavior for GID-change tests (especially boundary checks).

**Study notes**
- For this case, GID `1000` is comfortably in-range; failures are likely not from range policy unless modified.

---

## `config/etc/passwd`
**Purpose**
User account fixture to test side effects of group identity changes.

**Important symbols/config**
- `foo:x:1000:1000:::/bin/false` ties user `foo` primary GID to group `foo` (`1000`).
- Standard system users provide realistic background noise.

**Dependencies**
- Primary GID field depends on [`group`](#configetcgroup) entries.
- If `groupmod -g` updates referenced primary GIDs, this file is part of expected mutation surface.

**Integration role**
- Enables validation of whether group GID changes propagate to users with matching primary GID.

**Risks**
- If test expects propagation but tool/config path does not perform it, assertions may fail.
- Sparse user metadata (`::`) is fine for this case but limits coverage to ID linkage only.

**Study notes**
- `foo` is the key linkage probe between group metadata and user primary GID behavior.

---

## `config/etc/shadow`
**Purpose**
User password-aging/auth fixture for account completeness in test sandbox.

**Important symbols/config**
- Standard shadow fields present for system users.
- `Debian-exim:!` is locked.
- No `foo` shadow entry appears, despite `foo` existing in `passwd`.

**Dependencies**
- Generally paired with `passwd` usernames; mismatch here is notable.

**Integration role**
- Likely peripheral for a `groupmod`-focused test, but still part of full `/etc` fixture set used by shadow tools.

**Risks**
- `passwd`/`shadow` mismatch (`foo` missing) can be benign for group-only operations but may break stricter account-validation paths.
- Could mask unrelated failures if test helper checks account DB consistency globally.

**Study notes**
- Treat missing `foo` in `shadow` as intentional fixture minimalism unless the test explicitly validates user auth records.

