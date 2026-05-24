# Research: sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config/etc/gshadow

Source group: `group-004767-f5523d27693c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture inside a chroot used by a `shadow` `useradd` test case.
- **Important symbols/config**:
  - Canonical group record format: `name:x:GID:members`.
  - Includes core system GIDs (`root=0`, `daemon=1`, `users=100`, `nogroup=65534`) plus Debian-style service groups (`www-data`, `Debian-exim`, `crontab`).
  - Most member lists are empty, so tests likely focus on group existence/GID resolution rather than supplementary membership.
- **Dependencies**:
  - Must align with `/etc/gshadow` entries by group name.
  - Primary GIDs referenced from `/etc/passwd` must exist here.
- **Integration role**:
  - Provides deterministic group namespace for `useradd --root ... -D -e -g ...` behavior under test.
- **Risks**:
  - Distro-specific assumptions (Debian-like group set) can make tests brittle if reused across non-Debian fixtures.
  - If a test expects dynamic group creation, preexisting entries may mask failures.
- **Study notes**:
  - `x` means password data is externalized to `gshadow`.
  - Presence of `users` and `nogroup` is useful when auditing default-group selection logic.

### `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config/etc/gshadow`
- **Purpose**: Secure-group companion fixture to `/etc/group`.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (no valid group password / locked for direct group password auth).
  - `crontab` and `Debian-exim` use `x`, indicating shadow-managed/placeholder password state.
- **Dependencies**:
  - One-to-one name correspondence with `/etc/group` is expected.
  - Group admin/member lists should remain consistent with intended test baseline (mostly empty).
- **Integration role**:
  - Ensures `useradd` and related NSS/shadow code paths run with realistic split group credential storage.
- **Risks**:
  - Any mismatch against `/etc/group` can cause account-management tool errors and false negatives.
  - Mixed `*` vs `x` semantics may hide assumptions in parsers if tests don’t assert exact interpretation.
- **Study notes**:
  - Empty admin/member fields suggest the test target is defaults handling, not delegated group administration.

### `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config/etc/passwd`
- **Purpose**: Chroot-local user database fixture for the `useradd` test scenario.
- **Important symbols/config**:
  - Format: `name:x:UID:GID:gecos:home:shell`.
  - Contains standard system/service users (`root`, `daemon`, `www-data`, `Debian-exim`, `nobody`).
  - `Debian-exim` uses `/bin/false`; many service users use `/bin/sh`; `root` uses `/bin/bash`.
  - Primary GIDs map to `/etc/group` (for example `nobody` -> `65534` aligns with `nogroup`).
- **Dependencies**:
  - Password placeholder `x` requires `/etc/shadow`.
  - UID/GID mappings depend on `/etc/group` integrity.
- **Integration role**:
  - Defines preexisting account space so `useradd` can compute next UID/default values and collision checks.
- **Risks**:
  - Fixture assumes a legacy Debian-style account set; portability to other baseline policies may be limited.
  - Sparse interactive users may under-cover behavior tied to regular human accounts.
- **Study notes**:
  - Good file for tracing how `useradd -D` defaults interact with existing UID/GID ranges and shells.

### `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt hash (`$1$...`); most system users have `*` (locked/no login password).
  - `Debian-exim` has `!` (explicitly disabled password).
  - Aging values are mostly `min=0`, `max=99999`, `warn=7`, with historical `lastchg` day counts.
- **Dependencies**:
  - Must match `/etc/passwd` usernames exactly.
  - Account-lock semantics are interpreted by `shadow` tooling under test.
- **Integration role**:
  - Allows `useradd` test flow to run against realistic shadow-enabled authentication metadata in chroot mode.
- **Risks**:
  - Real hash material in test fixtures can be a policy concern, even if non-production.
  - Old `lastchg` values are static and may conceal bugs tied to current-date expiry behavior.
- **Study notes**:
  - Distinguish `*` vs `!` during analysis: both prevent normal password auth, but tools may report/handle states differently.

