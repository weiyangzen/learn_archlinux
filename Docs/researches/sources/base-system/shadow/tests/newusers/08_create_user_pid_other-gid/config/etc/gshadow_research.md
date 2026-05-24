# Research: sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/config/etc/gshadow

Source group: `group-006627-6613ed43ac4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `newusers` test case. Defines pre-existing groups before user creation logic runs.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:members`.
  - Mostly system groups with fixed low GIDs (`0..102`) plus `users:100`, `nogroup:65534`.
  - Empty member lists throughout; group membership is expected to be resolved/updated by test actions.
- **Dependencies**:
  - Must align with `/etc/gshadow` group names.
  - GIDs used here are referenced by `/etc/passwd` primary group IDs.
- **Integration role**:
  - Input state for `newusers` parser and account/group creation/update behavior.
  - Helps verify behavior when target user/group IDs may already exist or differ.
- **Risks**:
  - Any mismatch with `/etc/gshadow` or `/etc/passwd` can make failures ambiguous (parser vs fixture inconsistency).
  - Hardcoded distro-like IDs can be brittle if test expectations assume different defaults.
- **Study notes**:
  - Compare post-test diffs for inserted/modified group entries.
  - Check whether test expects new supplementary members to appear in the 4th field.

---

### FILE: `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/config/etc/gshadow`

- **Purpose**: Secure group database fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Format: `group_name:encrypted_password:admins:members`.
  - Most entries use `*` (no group password login); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty for all groups.
- **Dependencies**:
  - Must stay name-synchronized with `/etc/group`.
  - `newusers`/shadow tooling may update both files together when group metadata changes.
- **Integration role**:
  - Ensures test covers shadow-aware group handling, not only plain `/etc/group`.
- **Risks**:
  - Divergence from `/etc/group` can trigger integrity checks and obscure target behavior.
  - Different password markers (`*`, `x`) may affect expected output in strict comparisons.
- **Study notes**:
  - Verify whether the test asserts exact marker preservation or only structural correctness.
  - Track whether new group/user operations modify `gshadow` membership fields.

---

### FILE: `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/config/etc/passwd`

- **Purpose**: Baseline account database fixture before `newusers` execution.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - System/service users only; no regular human user entries.
  - `nobody` uses UID/GID `65534`; `Debian-exim` shell is `/bin/false`.
- **Dependencies**:
  - Each primary GID should map to an existing group in `/etc/group`.
  - Password placeholders (`x`) imply corresponding `/etc/shadow` entries.
- **Integration role**:
  - Starting point for validating account creation and UID/GID collision handling in `newusers`.
- **Risks**:
  - If UID/GID relations are inconsistent with group fixtures, test may fail before target path is exercised.
  - Service-account assumptions (homes/shells) may differ across environments if fixture gets reused incorrectly.
- **Study notes**:
  - For this case, focus on how newly created user’s UID/GID are chosen relative to existing IDs.
  - Check whether test expects append-only behavior vs in-place modification.

---

### FILE: `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/config/etc/shadow`

- **Purpose**: Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has empty password hash field; most system users use `*`; `Debian-exim` uses `!` (locked).
  - Aging values are mostly `12977/12991`, `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Usernames must match `/etc/passwd`.
  - `passwd` second field `x` expects these entries to exist.
- **Integration role**:
  - Validates that `newusers` handles shadow-backed password/account records consistently when creating users.
- **Risks**:
  - Empty root hash in fixture is intentionally permissive for tests but unsafe in real systems; accidental reuse is dangerous.
  - Marker semantics (`*` vs `!` vs empty) can affect lock/login expectations in assertions.
- **Study notes**:
  - Confirm whether this test case checks password-lock state transitions or only entry creation.
  - When debugging, verify user insertion order and shadow aging defaults applied to new accounts.

