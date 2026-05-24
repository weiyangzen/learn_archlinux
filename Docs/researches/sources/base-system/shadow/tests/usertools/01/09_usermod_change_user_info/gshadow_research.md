# Research: sources/base-system/shadow/tests/usertools/01/09_usermod_change_user_info/gshadow

Source group: `group-007285-a83cc2795508`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `group`

**Purpose**
- Group database fixture (`/etc/group`-style) for the `usermod_change_user_info` test case.
- Provides baseline primary/supplementary group state before mutation checks.

**Important symbols / configuration**
- Format: `group_name:passwd_placeholder:GID:member_list`.
- `test1:x:1000:` defines a dedicated test group with no explicit members.
- System groups cover common Debian-style IDs (`root`, `sudo`, `users`, `nogroup`, etc.).

**Dependencies**
- Must stay consistent with:
  - `passwd` GIDs (especially user primary group mapping).
  - `gshadow` group-name set.

**Integration role**
- `usermod` operations in this test likely validate that changing user info does not corrupt group membership/group DB structure.

**Risks**
- Cross-file UID/GID mismatch can cause false failures or hide regressions.
- Empty member lists can mask supplementary-group behavior unless test explicitly adds/removes members.

**Study notes**
- Check whether assertions compare full file content vs selective fields.
- Verify handling of group password placeholder `x` vs locked entries in `gshadow`.

---

### FILE: `gshadow`

**Purpose**
- Secure group database fixture (`/etc/gshadow`-style) paired with `group`.

**Important symbols / configuration**
- Format: `group_name:encrypted_pw:admins:members`.
- Most entries use `*` (no valid group password).
- `crontab` and `Debian-exim` use `x`; `test1:!::` indicates locked/no usable password for `test1`.

**Dependencies**
- Group names must align exactly with `group`.
- Semantics of `*`, `x`, `!` depend on shadow-utils parsing rules.

**Integration role**
- Ensures usermod-driven metadata changes don’t desynchronize `group` and `gshadow`.

**Risks**
- Inconsistent lock markers (`*`/`!`/`x`) may trigger parser/path differences.
- Missing parallel entries between `group` and `gshadow` can invalidate test outcomes.

**Study notes**
- Confirm whether test is sensitive to password-field token choice or only presence/consistency.

---

### FILE: `passwd`

**Purpose**
- User account fixture (`/etc/passwd`-style) containing system accounts plus target user `test1`.

**Important symbols / configuration**
- Format: `user:pw_placeholder:UID:GID:GECOS:home:shell`.
- Target account: `test1:x:1000:1:comment:/tmp:/bin/bash`.
  - UID `1000`, primary GID `1` (maps to `daemon` in this fixture), comment field set to `comment`.
- Includes `Debian-exim` with `/bin/false`, useful as non-login account baseline.

**Dependencies**
- `UID/GID` linkage to `group`.
- Username alignment with `shadow`.
- Test likely mutates user-info fields (GECOS/home/shell/login) and verifies persistence.

**Integration role**
- Primary subject of `usermod` change-user-info behavior; canonical source for non-password identity fields.

**Risks**
- Unusual `test1` primary GID (`1`) may be intentional edge coverage; accidental edits could remove that signal.
- Field-order assumptions are critical; malformed colon layout breaks parser behavior.

**Study notes**
- Focus on which “user info” fields this case expects to change and which must remain untouched.

---

### FILE: `shadow`

**Purpose**
- Password aging/auth fixture (`/etc/shadow`-style) for accounts in `passwd`.

**Important symbols / configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `test1:!:@TODAY@:0:99999:7:17:11201:`:
  - `!` means locked password.
  - `@TODAY@` is a template token (likely substituted at runtime) for deterministic date-sensitive checks.
  - Inactive/expire fields are explicitly populated.
- Most system users use `*` with standard aging defaults; `root` has a real hash.

**Dependencies**
- Username set must match `passwd`.
- Runtime harness must replace `@TODAY@`; otherwise parser or comparison failures.

**Integration role**
- Validates that user-info changes via `usermod` do not unintentionally alter password/aging fields, or that expected date fields are managed correctly.

**Risks**
- Date token substitution is a key fragility point.
- Mixing `*` and `!` lock states can affect auth-path expectations if tests assume one semantics.

**Study notes**
- Inspect harness logic for `@TODAY@` replacement and expected golden outputs after `usermod`.

