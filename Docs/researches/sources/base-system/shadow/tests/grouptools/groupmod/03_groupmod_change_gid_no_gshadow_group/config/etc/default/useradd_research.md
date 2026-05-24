# Research: sources/base-system/shadow/tests/grouptools/groupmod/03_groupmod_change_gid_no_gshadow_group/config/etc/default/useradd

Source group: `group-006171-bbeb8f7304a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/03_groupmod_change_gid_no_gshadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` grouptools scenario `groupmod_change_gid_no_gshadow_group`.
- Provides a controlled `/etc/default/useradd` baseline so test behavior is deterministic and not affected by host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify tools read config values rather than assuming `/bin/sh` or `/bin/bash`.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base path for created users.
- `INACTIVE=12`: password-expiry grace period before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) indicate optional behavior intentionally left disabled in this fixture.

**Dependencies**
- Consumed by `useradd(8)` behavior in the test environment.
- Indirectly relevant to `groupmod` test flow if test setup creates users/groups using defaults.
- Depends on parser semantics for `/etc/default/useradd` key/value format in shadow utilities.

**Integration role**
- Lives under a specific test case config tree, suggesting it is injected into an isolated test root/chroot.
- Helps reproduce edge-case behavior for group/GID modification when `gshadow` group entry is absent, by fixing surrounding account defaults.

**Risks / pitfalls**
- `EXPIRE=2007-12-02` is historical; can force immediate expiration logic in some code paths, potentially coupling tests to date-handling behavior.
- `SHELL=/bin/foobar` may fail account validation in stricter environments if code starts checking shell existence.
- `GROUP=10` assumes expected group mapping in fixture passwd/group files; mismatch could cause brittle test outcomes.

**Study notes**
- Cross-check this file against companion fixture files (`/etc/group`, `/etc/passwd`, potential `/etc/gshadow`) in the same test case to understand exact preconditions.
- Verify whether the target test actually invokes `useradd`; if not, this file may be legacy/shared fixture scaffolding rather than active input.
- If debugging failures, inspect whether test harness overlays this file into runtime `/etc/default/useradd` as intended.

