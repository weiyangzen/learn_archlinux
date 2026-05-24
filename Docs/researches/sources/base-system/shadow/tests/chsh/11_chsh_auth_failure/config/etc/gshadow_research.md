# Research: sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/config/etc/gshadow

Source group: `group-004811-bf0df24c432d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/config/etc/group`

**Purpose**
Defines group database fixture for the `chsh` auth-failure test environment.

**Important symbols / configuration**
- Standard system groups with expected low GIDs (`root`, `daemon`, etc.) to mimic a realistic `/etc/group`.
- `myuser:x:424242:` creates a dedicated group matching test user UID/GID pattern.
- `users:x:100:` and `nogroup:x:65534:` preserve common distro defaults likely relied on by NSS/parsing paths.

**Dependencies**
- Must align with `/etc/passwd` primary GIDs (`myuser` and `myuser2` both use GID `424242` there).
- Paired with `/etc/gshadow` entries for group shadow metadata consistency.

**Integration role**
Provides deterministic group resolution so `chsh` tests isolate authentication behavior rather than failing on account/group lookup inconsistencies.

**Risks**
- `myuser2` has no named group entry of its own (only shared `424242`), which is intentional but can confuse assumptions in unrelated tests.
- Any GID mismatch against `passwd` can cause false failures attributed to auth logic.

**Study notes**
- Treat this as a minimal-realistic fixture, not a complete system policy model.
- Shared primary group setup (`myuser` + `myuser2`) is likely deliberate to test auth path independent of group ownership edge cases.

---

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/config/etc/gshadow`

**Purpose**
Shadow group fixture companion to `/etc/group`, controlling secure group password/admin/member fields.

**Important symbols / configuration**
- Most groups use `*` (no usable group password).
- `crontab`, `Debian-exim`, `myuser` use `x` in password field, indicating shadow-managed/placeholder style entry.
- Empty admin/member lists across all groups keep group membership effects out of this test.

**Dependencies**
- One-to-one name alignment expected with `/etc/group`.
- Consumed by group-related libc/shadow tooling during account validation.

**Integration role**
Ensures group shadow lookups succeed consistently, preventing unrelated failures while testing `chsh` auth rejection behavior.

**Risks**
- Divergence from `/etc/group` (missing or extra group names) can trigger lookup warnings/errors.
- Mixed `*` vs `x` styles may hide assumptions if code incorrectly treats them as equivalent states.

**Study notes**
- For this test, group password semantics are mostly inert; presence/structure correctness is the key.

---

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/config/etc/passwd`

**Purpose**
Primary account fixture defining users, UIDs/GIDs, homes, and login shells for the auth-failure scenario.

**Important symbols / configuration**
- `myuser:x:424242:424242::/home:/bin/sh` and `myuser2:x:424243:424242::/home:/bin/sh` are likely test principals.
- Service/system accounts are included to resemble Debian-like baseline.
- Shell field diversity includes `/bin/false` for `Debian-exim`, helping ensure parser realism.
- `x` placeholders indicate password hashes are in `/etc/shadow`.

**Dependencies**
- Password auth outcome depends on corresponding `/etc/shadow` hashes.
- Shell-change validity depends on `/etc/shells`.
- Group resolution depends on `/etc/group` for primary GIDs.

**Integration role**
Defines identity and current shell state that `chsh` reads before attempting authentication and shell update.

**Risks**
- Both `myuser` and `myuser2` sharing one primary GID can affect ownership assumptions if reused outside this test.
- Home path `/home` (not `/home/myuser`) may be unrealistic; acceptable for this test but fragile for scripts expecting per-user homes.

**Study notes**
- This file sets the “who” and current shell; auth pass/fail comes from `shadow`, and allowed target shell comes from `shells`.

---

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/config/etc/shadow`

**Purpose**
Credential fixture controlling authentication success/failure behavior for `chsh`.

**Important symbols / configuration**
- `myuser` and `myuser2` have identical MD5-crypt style hashes (`$1$...`), suggesting known shared password in test data.
- System accounts mostly use `*` (non-login), `Debian-exim` uses `!` (locked).
- Aging fields are populated (`lastchg`, `min`, `max`, `warn`) with consistent values.

**Dependencies**
- Must match usernames in `/etc/passwd`.
- `chsh` PAM/auth stack uses this file (directly or through NSS/PAM) to validate password input.

**Integration role**
This is the decisive auth data source for the `11_chsh_auth_failure` case; test likely submits wrong credentials and expects denial despite otherwise valid account/shell setup.

**Risks**
- If test harness or platform disables MD5 hash support, auth behavior may differ from expected.
- Duplicate hashes for two users can mask user-specific auth-path bugs.

**Study notes**
- Focus on lock markers (`*`, `!`) vs real hashes when tracing account eligibility vs password verification flow.

---

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/config/etc/shells`

**Purpose**
Whitelist of valid login shells used by `chsh` to validate target shell choices.

**Important symbols / configuration**
- Includes common shells (`/bin/sh`, `/bin/csh`, `ksh`, `tcsh`, `zsh`) and rarer entries (`/usr/bin/es`, `/usr/bin/esh`, `/bin/sash`, `/bin/rbash`).
- `#/bin/zsh` commented out demonstrates parser should ignore commented lines.
- Current user shell `/bin/sh` (from `passwd`) is present and valid.

**Dependencies**
- Directly consumed by `chsh` shell validation logic.
- Interacts with `/etc/passwd` shell fields for current/target comparisons.

**Integration role**
Keeps shell-validation path green so this test isolates authentication failure rather than invalid-shell rejection.

**Risks**
- Path differences across distros (`/usr/bin/*` vs `/bin/*`) can cause portability issues if binary existence is enforced elsewhere.
- Comment parsing bugs could incorrectly include `#/bin/zsh`.

**Study notes**
- In this fixture set, `/etc/shells` is curated to avoid accidental invalid-shell failures; auth should remain the only failing gate.

