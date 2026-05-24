# Research: sources/base-system/shadow/tests/chage/24_chage_myuser-l_other/config/etc/gshadow

Source group: `group-004618-840bb16a265c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Group database fixture for `chage` test case `24_chage_myuser-l_other`.
- Establishes primary group `myuser` with GID `424242`, used by multiple test users in `passwd`.

**Important symbols/config**
- Standard `/etc/group` format: `name:password_placeholder:gid:members`.
- `myuser:x:424242:` is the key test-specific entry.
- System groups are mostly Debian-like defaults, likely to keep NSS/parsing behavior realistic.

**Dependencies**
- Must align with `/etc/passwd` GID assignments (`myuser1..7` all use GID `424242`).
- Related to `/etc/gshadow` entries for group security metadata.

**Integration role**
- Provides group resolution context so `chage -l` output is tested in a realistic account environment, not an isolated synthetic-only user file.

**Risks**
- Name mismatch risk: group is `myuser`, while users are `myuser1..7`; any test expecting literal `myuser` as username would fail if assumptions are wrong.
- If GID `424242` is changed in one file but not others, account lookup consistency breaks.

**Study notes**
- This fixture intentionally separates “target naming” from concrete users, useful for testing pattern/selection behavior around similarly named accounts.

---

## `config/etc/gshadow`
**Purpose**
- Shadowed group metadata fixture accompanying `group`.
- Supplies corresponding secure-group records for all groups, including `myuser`.

**Important symbols/config**
- `/etc/gshadow` format: `group:passwd:admins:members`.
- Most entries use `*` (locked/no direct group password use); some use `x`.
- Key line: `myuser:x::` mirrors the `group` file and keeps the record present.

**Dependencies**
- Must stay structurally synchronized with `/etc/group` (same group names expected).
- Parsed by shadow utilities that may validate group-shadow consistency.

**Integration role**
- Ensures test environment reflects a full shadow suite configuration, preventing false failures from missing `gshadow`.

**Risks**
- Divergence from `group` can trigger tool warnings/errors unrelated to `chage` logic.
- Mixed placeholders (`*` vs `x`) may affect behavior if tests ever touch group password semantics.

**Study notes**
- Even when not directly testing groups, shadow test harnesses often require these files to be complete to avoid side effects.

---

## `config/etc/passwd`
**Purpose**
- User account fixture defining test principals `myuser1..myuser7` and baseline system users.
- Provides UID/GID, shell, and home fields used by account lookup during `chage -l`.

**Important symbols/config**
- `/etc/passwd` format: `login:passwd_placeholder:uid:gid:gecos:home:shell`.
- Test users:
  - `myuser1` UID `424242`, GID `424242`
  - `myuser2..7` UID `424243..424248`, GID `424242`
- All test users use `/bin/bash` and `/home` (shared home path).

**Dependencies**
- Must match `/etc/shadow` usernames exactly for aging data lookup.
- GID `424242` depends on `group`/`gshadow` entry `myuser`.

**Integration role**
- Defines the account namespace that `chage` queries; multiple similarly prefixed usernames likely support comparative output checks.

**Risks**
- Shared home path for all test users is unrealistic; safe for parsing tests but can mask per-user home-related assumptions.
- Missing user `myuser` (only `myuser1..7` exist) can cause confusion if test naming is interpreted literally.

**Study notes**
- UID/GID sequencing suggests deliberate deterministic ordering for output or fixture readability.

---

## `config/etc/shadow`
**Purpose**
- Core aging-policy fixture for `chage -l` behavior validation.
- Encodes varied password-aging edge cases across `myuser1..7`.

**Important symbols/config**
- `/etc/shadow` format: `login:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- Test-user variations:
  - `myuser1`: baseline (`min=0,max=99999,warn=7`, no inactive/expire)
  - `myuser2`: non-default values (`lastchg=12992,min=1,max=99996,warn=5`)
  - `myuser3`: explicit empty inactive + `expire=0`
  - `myuser4`: explicit empty inactive + `expire=1`
  - `myuser5`: `inactive=0`, empty expire
  - `myuser6`: `inactive=1`, empty expire
  - `myuser7`: same as `myuser6` (likely duplicate/control case)
- Hashes use legacy MD5-crypt prefix `$1$` for deterministic fixture compatibility.

**Dependencies**
- Requires matching usernames in `/etc/passwd`.
- `chage` formatting depends on interpreting day-count fields against epoch-based date conversion.

**Integration role**
- This is the primary behavioral driver for the test; it exercises how `chage -l` renders unset vs zero vs one for `inactive` and `expire`.

**Risks**
- Ambiguity between empty field and `0` is exactly the fragile area; parser/output regressions are likely here.
- Legacy hash algorithm is fine for fixtures but unsuitable for real systems; can confuse readers unfamiliar with test-only data.

**Study notes**
- The `0`/`1` permutations indicate the test likely asserts human-readable strings like “never” vs concrete dates around epoch offsets.

