# Research: sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config_chroot/etc/login.defs

Source group: `group-004769-ca487b1b01d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config_chroot/etc/group`
**Purpose**
- Baseline group database inside the chroot fixture for shadow `useradd` tests.

**Important symbols / configuration**
- Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.) with conventional low GIDs.
- Custom high-ID principal: `myuser:x:424242:`.
- `users` group exists at `GID 100`.
- `nogroup` at `65534`.

**Dependencies**
- Must stay name-synchronized with [`/etc/gshadow`](#file-config_chrootetcgshadow).
- Primary/supplementary GIDs referenced by [`/etc/passwd`](#file-config_chrootetcpasswd) should resolve here.

**Integration role**
- `useradd -g` and related group resolution logic use this file in chroot mode.
- Provides deterministic group namespace for fixture-driven assertions.

**Risks**
- `testsuite` user in passwd uses GID `424243`, but no matching group entry exists here.
- Any GID/name drift vs `passwd` or `gshadow` can cause test failures that look like command bugs but are fixture inconsistencies.

**Study notes**
- Treat missing `424243` group as potentially intentional negative-state coverage; confirm via test expectations before “fixing”.

---

## FILE: `config_chroot/etc/gshadow`
**Purpose**
- Secure companion to `/etc/group` for group password/admin/member metadata.

**Important symbols / configuration**
- One entry per group name in `/etc/group`.
- Most entries use `*` (locked/no usable group password).
- `crontab`, `Debian-exim`, `myuser` use `x` in password field (not a hash), notable atypical fixture detail.

**Dependencies**
- Strong 1:1 coupling with `/etc/group` group names.
- Consumed by shadow tools (`gpasswd`, consistency checks, group-modifying operations).

**Integration role**
- Ensures group database appears complete enough for shadow utilities during chrooted execution.

**Risks**
- Nonstandard `x` values may behave differently across tools/checkers versus `*`/`!`.
- Any missing or extra group name vs `/etc/group` will trigger integrity issues.

**Study notes**
- If failures mention group password semantics, inspect how this shadow version interprets literal `x` in `gshadow`.

---

## FILE: `config_chroot/etc/login.defs`
**Purpose**
- Global defaults for login/shadow utilities; key policy source for `useradd` behavior.

**Important symbols / configuration**
- `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 1000`, `GID_MAX 60000`.
- `USERGROUPS_ENAB yes` (default user-private-group behavior unless overridden).
- Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- `UMASK 022`.
- `MAIL_DIR /var/mail`.
- `ENV_SUPATH` / `ENV_PATH` set.

**Dependencies**
- Read by shadow utilities (`useradd`, `newusers`, etc.) alongside `/etc/default/useradd` defaults.
- Effective behavior may still be PAM-influenced for auth/login-time items.

**Integration role**
- Defines baseline policy context for `useradd -D -e -g` test scenarios in chroot.
- Critical for deterministic UID/GID allocation and group-creation defaults.

**Risks**
- Behavioral assumptions can break if test expects `/etc/default/useradd` precedence instead of `login.defs`.
- Commented/obsolete options may mislead maintainers if treated as active config.

**Study notes**
- For this test family, focus on `USERGROUPS_ENAB`, UID/GID bounds, and any defaults changed by `useradd -D`.

---

## FILE: `config_chroot/etc/passwd`
**Purpose**
- User account map fixture for chrooted shadow tests.

**Important symbols / configuration**
- Standard system/service users plus:
  - `myuser:x:424242:424242::/home/:/bin/sh`
  - `testsuite::424243:424243::/home:/bin/bash`
- `testsuite` has empty passwd field in `/etc/passwd` and high UID/GID.
- `myuser` home path is `/home/` (not `/home/myuser`), potentially intentional.

**Dependencies**
- Primary GIDs should resolve in `/etc/group` (except noted `424243` mismatch).
- Password/auth data normally expected in `/etc/shadow`.

**Integration role**
- Pre-existing account state against which `useradd` default-setting and account-creation logic is exercised.

**Risks**
- `testsuite` has no corresponding `/etc/shadow` entry in provided fixture.
- Missing group for GID `424243` can trigger lookup/validation edge cases.
- Noncanonical home path for `myuser` may affect tests that assume per-user homes.

**Study notes**
- This file appears intentionally imperfect to stress robustness and consistency checks, not just happy-path account creation.

---

## FILE: `config_chroot/etc/shadow`
**Purpose**
- Secure password/aging database for users in fixture chroot.

**Important symbols / configuration**
- `root` and `myuser` have MD5-style hashes (`$1$...`).
- Service users mostly locked with `*`.
- `Debian-exim` uses `!` (explicitly locked).
- Aging fields align with long max age (`99999`) and warn `7`.

**Dependencies**
- Must correspond to `/etc/passwd` usernames for full account consistency.
- Parsed by auth/account tools in shadow suite.

**Integration role**
- Supplies account lock/aging/password state used when user-management commands read/update account metadata.

**Risks**
- `testsuite` exists in `/etc/passwd` but is absent here, creating deliberate or accidental inconsistency.
- MD5 hashes may be legacy; if tests assume modern hash defaults, interpretation differences can appear.

**Study notes**
- Distinguish lock markers (`*` vs `!`) in assertions; tools may treat them differently for account usability/administrative lock semantics.

