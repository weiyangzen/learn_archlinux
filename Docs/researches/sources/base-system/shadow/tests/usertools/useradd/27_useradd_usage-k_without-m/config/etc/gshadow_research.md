# Research: sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/config/etc/gshadow

Source group: `group-007802-ed1eab134e7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a `useradd` test case (`usage -k without -m`), providing baseline group database content.
- **Important symbols/configuration**:
  - Standard `name:x:GID:members` format.
  - Includes many low/system GIDs (`root=0`, `daemon=1`, `users=100`, `nogroup=65534`) and service groups (`www-data`, `crontab`, `Debian-exim`).
  - Member lists are empty, so group membership side effects are easy to detect in test diffs.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - Interacts with `passwd` via primary GID references.
- **Integration role**:
  - Acts as authoritative initial group state for the test sandbox; `useradd` behavior is evaluated against this baseline.
- **Risks**:
  - Any mismatch with `gshadow` or missing referenced GIDs can cause failures unrelated to the target `useradd` option behavior.
  - Distribution-specific IDs may hide portability assumptions.
- **Study notes**:
  - Check whether the test expects `useradd` to create/modify groups when `-k` is used without `-m`; this file helps isolate that.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) aligned to the same group namespace as `group`.
- **Important symbols/configuration**:
  - `name:password:admins:members` format.
  - Most entries use `*` (locked/no valid group password); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty throughout.
- **Dependencies**:
  - Must mirror all group names from `group`.
  - Used by shadow tools when validating or updating group metadata.
- **Integration role**:
  - Ensures test environment includes both public and shadow group databases so `useradd`/related tools run under realistic shadow-enabled conditions.
- **Risks**:
  - Divergence from `group` can trigger integrity errors and mask real test intent.
  - Password marker differences (`*` vs `x`) could affect edge behavior if group password logic is touched.
- **Study notes**:
  - For this specific usage test, likely mostly a consistency prerequisite rather than the primary assertion target.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture for account namespace before running `useradd`.
- **Important symbols/configuration**:
  - Standard `name:x:UID:GID:GECOS:home:shell`.
  - Contains system/service users plus `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `Debian-exim` uses `/bin/false`; many system shells are `/bin/sh`.
  - Presence of UID/GID `1000` consumed by `foo` is important for allocation behavior.
- **Dependencies**:
  - GIDs reference values defined in `group`.
  - Password placeholders (`x`) imply actual hashes/locks are in `shadow`.
- **Integration role**:
  - Primary source for existing usernames/UIDs and home/shell defaults against which `useradd` computes new entries.
  - In a `-k` without `-m` scenario, home path handling is likely central; this fixture provides contrast with `/nonexistent`.
- **Risks**:
  - If test expects first free UID behavior, pre-existing `foo` at UID 1000 materially changes outcomes.
  - Nonexistent home directories may affect tooling that assumes home existence.
- **Study notes**:
  - Track whether the test checks entry creation only (passwd/shadow updates) versus filesystem side effects (home copy from skeleton should not occur without `-m`).

## FILE: `sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password-aging and lock state in the test environment.
- **Important symbols/configuration**:
  - Standard `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`), most system accounts use `*` (disabled), `Debian-exim` uses `!` (locked).
  - Aging fields commonly `0:99999:7` with historic day counts (`12977`, `12991`).
- **Dependencies**:
  - Must align with usernames in `passwd`.
  - Parsed/updated by shadow utilities during account creation.
- **Integration role**:
  - Provides realistic credential backend so `useradd` can add a new shadow entry or leave lock defaults as expected by test assertions.
- **Risks**:
  - Username mismatch with `passwd` will cause account DB inconsistencies.
  - Hash/lock marker semantics (`*` vs `!`) can influence auth-state expectations in adjacent tests.
- **Study notes**:
  - In this case, focus on whether new user shadow entry creation is independent of `-k`/`-m` filesystem behavior, which this fixture helps separate.

