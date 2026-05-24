# Research: sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/config/etc/gshadow

Source group: `group-007934-67a36ac50c60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
Defines baseline Unix group database for the `useradd` usertools test fixture.

**Important symbols / configuration**
- Standard system groups with fixed low GIDs (`root:0`, `daemon:1`, …).
- `users:x:100:` provides the first regular-user-style group baseline.
- `nogroup:x:65534:` is the overflow/unprivileged mapping.
- Includes service/test-relevant groups like `sudo`, `shadow`, `www-data`, `crontab`, `Debian-exim`.
- `crontab` and `Debian-exim` are present with explicit GIDs (`101`, `102`).

**Dependencies**
- Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- Consumed by `useradd`/NSS behavior in test setup.

**Integration role**
Acts as canonical group state before `useradd` is exercised (likely validating account creation and group assignment behavior against known IDs).

**Risks**
- Any GID/name mismatch with `passwd` or `gshadow` can cause false test failures.
- Reordering or changing legacy IDs may alter expected allocation behavior.

**Study notes**
- This fixture resembles Debian-like historical system account layout, useful for compatibility-path tests rather than minimal modern defaults.

---

## `config/etc/gshadow`
**Purpose**
Provides shadowed group metadata companion to `group` for the same fixture.

**Important symbols / configuration**
- One entry per `group` name; format `group:passwd:admins:members`.
- Most entries use `*` (no usable group password).
- `crontab` and `Debian-exim` use `x` in password field, differing from `*` pattern.

**Dependencies**
- Must remain name-aligned with `group`; missing/extra entries can break tooling expectations.
- Used by shadow-aware group utilities in user management tests.

**Integration role**
Enables test coverage of environments where both `group` and `gshadow` exist, including edge behavior in password-field handling.

**Risks**
- Divergence from `group` can trigger parser or sync issues.
- Unusual `x` vs `*` usage may be intentional test signal; changing it may invalidate scenario intent.

**Study notes**
- Empty admin/member lists across all groups keep focus on structural validity, not membership semantics.

---

## `config/etc/passwd`
**Purpose**
Defines baseline account database for test execution prior to `useradd`.

**Important symbols / configuration**
- Core system users with fixed UIDs/GIDs (`root`, `daemon`, `bin`, etc.).
- Service users included (`www-data`, `Debian-exim`).
- `nobody:65534:65534` present as unprivileged catch-all account.
- Shells vary to encode account intent (`/bin/sh`, `/bin/false`, `/bin/sync`).

**Dependencies**
- Primary GIDs must exist in `group`.
- Username set should correspond to `shadow` entries for password-aging semantics.

**Integration role**
Reference identity state used by `useradd` tests to validate UID allocation, home/shell defaults, and interactions with existing system accounts.

**Risks**
- UID/GID drift can change `useradd` next-ID behavior and break expected outputs.
- Missing counterpart entries in `shadow` can alter security-policy code paths.

**Study notes**
- No regular human user is precreated; this keeps new-user creation assertions deterministic.

---

## `config/etc/shadow`
**Purpose**
Provides password and aging policy database matching `passwd` accounts.

**Important symbols / configuration**
- `root` has an actual hash; many system accounts use `*` (disabled login).
- `Debian-exim` uses `!` (explicitly locked).
- Aging fields mostly standardized: `min=0`, `max=99999`, `warn=7`.
- Date field values (`12977`, `12991`) indicate fixed historical fixture data, not runtime-generated values.

**Dependencies**
- Entry names should align with `passwd`.
- Shadow presence/absence likely central to this test family (`...no_shadow_file` naming), so this file may be copied/removed by harness logic.

**Integration role**
Allows `useradd` behavior to be checked under shadow-enabled account policy, including locked/system account handling.

**Risks**
- Changing lock markers (`*`/`!`) can alter authentication-path assumptions.
- Field-count/format deviations can cause parser failures in tools under test.

**Study notes**
- Mixed lock semantics (`*` vs `!`) are often deliberate to test tool behavior across “no password” vs “locked” states.

