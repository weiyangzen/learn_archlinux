# Research: sources/base-system/shadow/tests/convtools/22_grpunconv_usage_option/config/etc/gshadow

Source group: `group-005091-639cb08ff682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Plain `/etc/group` fixture for a `shadow` convtools test case (`22_grpunconv_usage_option`), providing canonical group-name → GID mappings and member lists (all empty here).

**Important symbols/config**
- Format: `group_name:passwd_placeholder:gid:members`.
- Most entries use `x` in field 2, signaling group secrets are expected in `gshadow`.
- Includes standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus distro-specific ones (`Debian-exim`, `crontab`).

**Dependencies**
- Must align with `gshadow` for same group names.
- GIDs should be consistent with account primary groups in `passwd` (e.g., `www-data:33`, `Debian-exim:102`).

**Integration role**
- Acts as one half of group credential split state (public metadata in `group`, secure data in `gshadow`) that `grpunconv`-related tests validate.

**Risks**
- Any name/GID drift versus `passwd` or `gshadow` can cause false negatives in conversion/synchronization tests.
- Empty member lists limit coverage for supplementary-group membership behavior.

**Study notes**
- Check whether the test asserts content rewrite, file merge semantics, or only CLI usage/error behavior.

---

## `config/etc/gshadow`
**Purpose**
- Secure group database fixture paired with `/etc/group`, used to represent pre-conversion or split-storage group state.

**Important symbols/config**
- Format: `group_name:encrypted_password:admins:members`.
- Most groups use `*` (locked/no valid password); `crontab` and `Debian-exim` use `x`.
- Admin/member fields are empty for all entries.

**Dependencies**
- Entry set should match `/etc/group` exactly by group name.
- Tool behavior depends on interpretation of `*` vs `x` in password field.

**Integration role**
- Provides the shadow-side data source expected by `grpunconv` workflows that consolidate/translate group credential storage.

**Risks**
- Mixed `*`/`x` values are intentional test signal; accidental normalization could hide regression.
- No admin/member population means limited coverage of merge precedence for those fields.

**Study notes**
- Track whether test checks preservation or transformation of second-field markers during conversion.

---

## `config/etc/passwd`
**Purpose**
- Account metadata fixture supplying user→UID/GID linkage needed to validate consistency with group files in the same test environment.

**Important symbols/config**
- Format: `user:passwd_placeholder:uid:gid:gecos:home:shell`.
- Password field is `x` for all listed users (indirection to `/etc/shadow`).
- Includes system/service users and `Debian-exim` with `/bin/false`; `nobody` uses UID/GID `65534`.

**Dependencies**
- Primary GIDs must exist in `/etc/group` (e.g., `man:12`, `games:60`, `Debian-exim:102`).
- User names map to `/etc/shadow` entries for password-aging/auth state.

**Integration role**
- Supplies cross-file identity context so convtools tests run against realistic NSS-style account/group relationships.

**Risks**
- Missing users for some groups is normal, but unexpected UID/GID mismatches can confound failures attributed to `grpunconv`.
- Service-account shells/homes are distro-like and may affect assumptions if tests execute login-related helpers.

**Study notes**
- If debugging failures, verify only group-conversion logic is under test, not user-account policy logic.

---

## `config/etc/shadow`
**Purpose**
- Secure password/aging fixture corresponding to `passwd`, completing a realistic `/etc` credential set for the test case.

**Important symbols/config**
- Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an MD5-crypt style hash (`$1$...`); most others are `*` (locked); `Debian-exim` is `!` (explicitly disabled).
- Aging fields are populated (`min=0`, `max=99999`, `warn=7`) with fixed day counts.

**Dependencies**
- Must include same usernames as `/etc/passwd`.
- Although `grpunconv` targets group files, these entries keep fixture completeness for tools expecting full account databases.

**Integration role**
- Stabilizes test environment by providing coherent shadow state, reducing unrelated failures from account lookups/auth metadata parsing.

**Risks**
- Legacy hash type in fixture (`$1$`) is weak by modern policy, but acceptable for deterministic tests; policy scanners may flag it.
- Static day counts can become semantically “old” over time, though usually irrelevant for this test scope.

**Study notes**
- Treat this file as environmental scaffolding unless the test harness explicitly inspects user-password semantics.

