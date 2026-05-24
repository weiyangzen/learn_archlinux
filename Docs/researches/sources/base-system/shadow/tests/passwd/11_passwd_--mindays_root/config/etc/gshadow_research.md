# Research: sources/base-system/shadow/tests/passwd/11_passwd_--mindays_root/config/etc/gshadow

Source group: `group-006866-7a1b7cfdea4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Group database fixture for the `passwd` test case `11_passwd_--mindays_root`.
- Provides deterministic GID/name mapping used by NSS/libc lookups during passwd/shadow operations.

**Important symbols/config**
- Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus test-relevant regular group `foo:x:1000:`.
- Uses classic `/etc/group` format: `name:passwd_placeholder:gid:members`.
- Most entries have empty member lists; this keeps group membership effects minimal.

**Dependencies**
- Must stay consistent with `etc/passwd` primary GIDs (e.g., `root` gid `0`, `foo` gid `1000`).
- Should align with `etc/gshadow` group-name set.

**Integration role**
- Baseline group context so passwd-related tests focus on password-aging behavior, not group-resolution failures.

**Risks**
- Missing group for a passwd primary GID would cause account parsing/runtime failures.
- Divergence from `gshadow` entries can produce tool warnings or edge-case behavior in group utilities.

**Study notes**
- Fixture is Debian-like and intentionally broad (many system groups) to mimic realistic host state while remaining static.

---

### `config/etc/gshadow`
**Purpose**
- Secure group shadow fixture corresponding to `/etc/group` for the same passwd test environment.

**Important symbols/config**
- Format: `group:encrypted_passwd:admins:members`.
- Most groups use `*` (no group password/locked); some (`crontab`, `Debian-exim`) use `x`.
- Includes `foo:*::` to match test user’s group presence.

**Dependencies**
- Group names should match `/etc/group` exactly for clean consistency.
- Used by shadow/group management tools that consult both files.

**Integration role**
- Completes the account database fixture so utilities under test run in a realistic “shadow-enabled” setup.

**Risks**
- Inconsistent entries vs `/etc/group` can trigger errors in `grpck`-like validation or unexpected behavior in group tools.
- `x` vs `*` differences may affect semantics in some tooling; here likely intentional fixture data.

**Study notes**
- Empty admin/member lists reduce confounders; this test is not about delegated group administration.

---

### `config/etc/passwd`
**Purpose**
- User account fixture consumed by passwd/shadow test for root password-aging option behavior.

**Important symbols/config**
- Root entry: `root:x:0:0:...:/bin/bash`.
- Test subject account: `foo:x:1000:1000:::/bin/false`.
- System/service users included (`daemon`, `www-data`, `Debian-exim`, etc.) for realistic baseline.
- Password field is `x` for shadow indirection, requiring `/etc/shadow`.

**Dependencies**
- UID/GID links must match `/etc/group` and shadow entries.
- `foo` and `root` must exist in `/etc/shadow` for passwd aging tests.
- Shell/home values can affect auxiliary behavior in some tools, though not central here.

**Integration role**
- Defines account identities that `passwd` targets; root account is central for `--mindays` scenario.

**Risks**
- UID/GID mismatch across files can invalidate test assumptions.
- Missing or altered root entry would directly break intended test path.
- Disabled shells (`/bin/false`) on service/test users may affect unrelated login-based checks.

**Study notes**
- Fixture minimizes per-user custom fields, signaling focus on password metadata rather than login workflows.

---

### `config/etc/shadow`
**Purpose**
- Password/aging metadata fixture for the test; primary source for `--mindays` behavior.

**Important symbols/config**
- Root shadow line: `...:12991:0:99999:7:::` where `min=0` (5th field) is key baseline.
- `foo` has hashed password and same aging policy shape (`min=0`, `max=99999`, `warn=7`).
- Many system users are locked (`*`), `Debian-exim` uses `!` (disabled password).
- Hash prefix `$1$` indicates MD5-crypt in fixture credentials.

**Dependencies**
- Must correspond one-to-one with `/etc/passwd` usernames.
- `passwd` command behavior under test likely mutates or validates `min` days for `root`.

**Integration role**
- Core artifact for verifying password aging updates; `passwd --mindays` should read/write this file deterministically.

**Risks**
- Field-order mistakes in shadow entries would silently change test meaning.
- Outdated hash algorithm (`$1$`) is insecure in production, but acceptable as deterministic test data.
- If root `min` is pre-set unexpectedly, expected delta/assertions may fail.

**Study notes**
- Numeric day fields are days since Unix epoch; fixture dates are historical and mainly serve reproducibility, not real policy currency.

