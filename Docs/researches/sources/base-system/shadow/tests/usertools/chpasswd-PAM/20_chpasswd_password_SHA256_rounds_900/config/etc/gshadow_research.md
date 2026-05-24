# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/20_chpasswd_password_SHA256_rounds_900/config/etc/gshadow

Source group: `group-007623-bc518ca1bc25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**  
Baseline `/etc/group` fixture for the `chpasswd-PAM` test case (`SHA256_rounds_900`). Defines group namespace and numeric GIDs used when the test environment is assembled.

**Important symbols/configuration**  
- Format: `group_name:passwd_placeholder:GID:member_list`.
- Mostly system groups (`root`, `daemon`, `shadow`, `sudo`, etc.) plus `crontab` and `Debian-exim`.
- `x` in field 2 indicates group passwords are expected in `/etc/gshadow`.

**Dependencies**  
- Must stay consistent with `gshadow` group names and GIDs used by `passwd` user primary groups.
- Consumed by user/group lookup in libc/NSS inside the test runtime.

**Integration role**  
Provides deterministic group metadata so `chpasswd`/PAM behavior is tested without host-system variance.

**Risks**  
- Drift between `group` and `gshadow` entries can cause lookup or permission edge failures.
- Fixture is distro-shaped (Debian-style system groups), so portability assumptions may leak into tests.

**Study notes**  
Check cross-file consistency: group names in `group` should exist in `gshadow`; user primary GIDs from `passwd` should resolve here.

---

### `config/etc/gshadow`
**Purpose**  
Companion secure group database fixture for `/etc/group`.

**Important symbols/configuration**  
- Format: `group_name:encrypted_passwd:admins:members`.
- Most groups use `*` (locked/no direct group password auth).
- `crontab` and `Debian-exim` use `x` placeholder.

**Dependencies**  
- Mirrors `group` entries one-for-one.
- Interacts with tools that inspect/modify secure group data (`gpasswd`, shadow utils internals).

**Integration role**  
Ensures group-password semantics are defined in the test root, preventing host fallback behavior.

**Risks**  
- `x` vs `*` semantics can affect auth paths if a test unexpectedly exercises group-password logic.
- Missing/misaligned rows vs `group` can break strict parsers/tools.

**Study notes**  
For this specific `chpasswd` test, `gshadow` is mostly environmental scaffolding, but consistency still matters for reproducibility.

---

### `config/etc/passwd`
**Purpose**  
User account fixture (`/etc/passwd`) supplying account identities, UIDs/GIDs, homes, and shells for the PAM test environment.

**Important symbols/configuration**  
- Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
- Password field is `x` for all users (real hashes in `/etc/shadow`).
- Includes common system users plus `Debian-exim`; `nobody` maps to `65534`.

**Dependencies**  
- Primary GIDs must exist in `group`.
- User names must align with entries in `shadow`.

**Integration role**  
Defines account targets and identity database that `chpasswd` operates against.

**Risks**  
- If test expects a specific target user not present here, behavior can become “user not found” instead of hashing-path validation.
- Shell/home defaults are not security-critical for `chpasswd` but can affect side-effect checks in broader suites.

**Study notes**  
Good to verify which user `chpasswd` updates in this scenario and whether that user’s initial state in `shadow` matches test assertions.

---

### `config/etc/shadow`
**Purpose**  
Secure password fixture (`/etc/shadow`) containing initial password hashes and aging policy before `chpasswd` execution.

**Important symbols/configuration**  
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` starts with `$1$...` hash (MD5-crypt prefix), while most service accounts are `*` (locked) and `Debian-exim` is `!` (disabled login).
- Aging values are mostly `12977/12991`, `min=0`, `max=99999`, `warn=7`.

**Dependencies**  
- Must align with `passwd` usernames.
- Hash algorithm/round behavior is influenced by PAM and login.defs configuration outside this snippet.

**Integration role**  
Acts as the pre-change state that the test likely mutates and then inspects to confirm SHA-256 with 900 rounds behavior.

**Risks**  
- Initial `root` hash using MD5 prefix (`$1$`) can confuse analysis unless understood as precondition, not expected output.
- Time-based fields (`lastchg`) are static fixture values; tests comparing dates too strictly may become fragile.

**Study notes**  
Key validation point for this work item: after running `chpasswd`, updated hash prefix and rounds encoding in this file should match test expectations (from PAM policy), not this initial snapshot.

