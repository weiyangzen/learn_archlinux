# Research: sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/config/etc/gshadow

Source group: `group-007922-3e8a74c465b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group` (57_useradd_usage-D_not_first_option)
- **Purpose**: Group database fixture for a `shadow` `useradd` test case; path suggests it supports CLI-usage behavior when `-D` is not the first option.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Mostly system groups with fixed low GIDs (`root=0`, `daemon=1`, …), plus typical Debian-like entries (`sudo`, `nogroup`, `Debian-exim`).
  - `passwd` field is usually `x`, indicating shadowed group passwords (paired with `gshadow`).
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - GIDs should match primary GIDs referenced by accounts in `passwd`.
- **Integration role**:
  - Provides deterministic group namespace so `useradd` behavior is tested against known IDs and preexisting names.
- **Risks**:
  - Any mismatch with `gshadow`/`passwd` can create false failures unrelated to `-D` parsing/usage logic.
  - Distribution-specific baseline (Debian-like) may hide portability assumptions.
- **Study notes**:
  - Check one-to-one group name parity with `gshadow`.
  - Verify account primary GIDs in `passwd` exist here.

## `config/etc/gshadow` (57_useradd_usage-D_not_first_option)
- **Purpose**: Shadow group-password fixture complementing `group`.
- **Important symbols/config**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/disabled group password); `crontab` and `Debian-exim` use `x`.
  - Empty admin/member lists across entries.
- **Dependencies**:
  - Requires exact group-name alignment with `group`.
  - `x`/`*` semantics depend on libc/shadow tooling behavior.
- **Integration role**:
  - Ensures tests run with realistic shadow-group state while focusing on `useradd` option handling.
- **Risks**:
  - Inconsistent password markers (`x` vs `*`) could affect edge-case tools that inspect group password policy.
- **Study notes**:
  - Confirm why only specific groups use `x`; likely fixture fidelity to source distro defaults, not test focus.

## `config/etc/passwd` (57_useradd_usage-D_not_first_option)
- **Purpose**: Account database fixture establishing baseline users before `useradd` test execution.
- **Important symbols/config**:
  - `/etc/passwd` format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Contains only system/service accounts plus `root`; no normal interactive users.
  - `x` in password field implies real hashes are in `shadow`.
  - Includes non-login/service shells (`/bin/false`, `/bin/sh`) matching service accounts.
- **Dependencies**:
  - Primary GIDs must exist in `group`.
  - User names must align with `shadow`.
- **Integration role**:
  - Defines starting UID/GID landscape so `useradd` default/query behavior can be evaluated deterministically.
- **Risks**:
  - If UID/GID ranges differ from expected defaults in test harness, assertions about generated IDs may drift.
- **Study notes**:
  - Pay attention to boundary accounts like `nobody` (65534), often relevant for default-range logic.

## `config/etc/shadow` (57_useradd_usage-D_not_first_option)
- **Purpose**: Password-aging/auth fixture paired with `passwd` for shadow-aware account state.
- **Important symbols/config**:
  - `/etc/shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash string; most system users use `*` (disabled login); `Debian-exim` uses `!` (locked).
  - Aging fields mostly `0:99999:7` style defaults.
- **Dependencies**:
  - Must match usernames in `passwd`.
  - Shadow semantics depend on PAM/login tooling expectations in the test environment.
- **Integration role**:
  - Supplies realistic auth metadata while `useradd` CLI behavior is tested; avoids coupling to host `/etc/shadow`.
- **Risks**:
  - Presence of a real-looking root hash (legacy MD5-style prefix `$1$`) is safe as fixture data but could trigger policy/lint concerns.
  - Username mismatch with `passwd` would break setup before `useradd` logic is exercised.
- **Study notes**:
  - For this test family, likely most important is structural validity and name parity, not actual password material.

