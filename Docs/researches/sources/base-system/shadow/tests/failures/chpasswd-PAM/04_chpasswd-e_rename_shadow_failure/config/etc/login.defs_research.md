# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/04_chpasswd-e_rename_shadow_failure/config/etc/login.defs

Source group: `group-005212-d8268a4fc961`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Baseline `/etc/group` fixture for the `chpasswd-PAM/04_chpasswd-e_rename_shadow_failure` failure test.

**Important symbols/config**
- Standard system groups plus test-facing entries: `crontab` (GID 101), `Debian-exim` (102), `foo` (1000).
- Uses `x` in password field consistently, implying group secrets are expected in `/etc/gshadow`.

**Dependencies**
- Parsed by libc/NSS and shadow tools (`chpasswd`, `usermod`, etc.) alongside `/etc/gshadow`.

**Integration role**
- Provides group/GID mapping that must stay coherent with `/etc/passwd` and `/etc/gshadow` during password update flows.

**Risks**
- Any GID/name mismatch against `passwd`/`gshadow` can create secondary failures that mask the intended rename-failure condition.

**Study notes**
- `foo` appears as the non-system test user; verify all user/group cross-links for `foo` stay aligned.

---

## `config/etc/gshadow`
**Purpose**
- Companion secure group database fixture for the same failure scenario.

**Important symbols/config**
- Most entries use `*` (no valid group password).
- `crontab` and `Debian-exim` use `x` in gshadow password field (distinct from the common `*` pattern).
- `foo:*::` exists, matching the test user’s primary group.

**Dependencies**
- Must correspond entry-for-entry with `/etc/group`.

**Integration role**
- Ensures shadow suite sees a complete group-security dataset while exercising password-update behavior elsewhere.

**Risks**
- Divergence from `/etc/group` may trigger validation errors unrelated to rename failure.

**Study notes**
- Mixed `*`/`x` patterns are worth checking in parser behavior and expected fixture normalization rules.

---

## `config/etc/login.defs`
**Purpose**
- Global shadow/login defaults used by account-management tools in the fixture environment.

**Important symbols/config**
- Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- UID/GID allocation ranges: `UID_MIN 1000`, `GID_MIN 100`.
- PAM-era note blocks indicate many legacy options are obsolete/overridden by PAM.
- Paths/environment defaults: `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`.

**Dependencies**
- Read by shadow utilities; effective behavior may be partially superseded by PAM modules/config.

**Integration role**
- Supplies deterministic policy defaults so the failure test focuses on file-operation behavior (rename failure) rather than policy drift.

**Risks**
- If test harness expects PAM to dominate, changing `login.defs` may have limited effect and cause confusing assumptions.

**Study notes**
- For `chpasswd -e` with PAM, verify exactly which fields are consulted vs ignored in this specific build/runtime.

---

## `config/etc/passwd`
**Purpose**
- User account fixture for the failure test.

**Important symbols/config**
- Standard system users plus `foo:x:1000:1000:::/bin/false`.
- `nobody:foo:65534:65534:...` is notable: password field is `foo` instead of `x`.
- `Debian-exim` and `foo` are non-login (`/bin/false`), consistent with service/test identities.

**Dependencies**
- Must align with `/etc/shadow` for shadowed accounts and with `/etc/group` for primary GIDs.

**Integration role**
- Provides the target identity set that `chpasswd` processes (likely including `foo`) before hitting the intended shadow rename failure path.

**Risks**
- Nonstandard `nobody` password field may introduce edge behavior in tools expecting universal shadow (`x`) usage.

**Study notes**
- Confirm test inputs target intended users; otherwise unusual `nobody` entry could become a confounder.

---

## `config/etc/shadow`
**Purpose**
- Secure password database fixture central to `chpasswd -e` behavior.

**Important symbols/config**
- `root` has an MD5-crypt hash (`$1$...`), indicating legacy hash format in fixture data.
- Most system accounts are `*` (disabled password auth).
- `Debian-exim` and `foo` use `!` (locked).
- Aging fields are populated consistently (`lastchg`, `min`, `max`, `warn`).

**Dependencies**
- Coupled with `/etc/passwd`; updated by shadow tools and PAM stack interactions.

**Integration role**
- Primary file expected to be rewritten/renamed during password updates; this test case’s path indicates failure is induced at shadow rename stage.

**Risks**
- Hash/lock-marker differences (`*` vs `!`) can affect authentication semantics and must be preserved in fixture expectations.

**Study notes**
- When analyzing test assertions, focus on atomic update behavior (`shadow` temp/write/rename) and post-failure state integrity.

