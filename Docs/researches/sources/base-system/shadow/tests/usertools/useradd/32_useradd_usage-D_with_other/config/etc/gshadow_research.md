# Research: sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/gshadow

Source group: `group-007822-47a23e163367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## 1) [sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/group)

- **Purpose**: Baseline group database fixture (`name:passwd:GID:members`) for this `useradd` test case.
- **Important symbols/config**:
  - Standard low-numbered system groups (`root`=0, `daemon`=1, …).
  - Regular user group baseline `users:x:100:`.
  - High reserved group `nogroup:x:65534:`.
  - Extra groups `crontab` (101) and `Debian-exim` (102) align with `passwd` service user setup.
- **Dependencies**: Parsed by Shadow tools (`useradd`/`group*`) and any NSS-compatible lookup path during test execution.
- **Integration role**: Provides deterministic GID namespace so `useradd` behavior (especially default/group-related logic) can be validated reproducibly.
- **Risks**:
  - If this file drifts from `gshadow`, tools that expect pair consistency may warn/fail.
  - UID/GID allocation tests can become flaky if IDs are changed.
- **Study notes**: Track whether test assertions expect no mutation of this file when invoking `useradd -D` with extra options.

## 2) [sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/gshadow)

- **Purpose**: Shadowed group-password/admin database fixture (`name:passwd:admins:members`).
- **Important symbols/config**:
  - Most entries use `*` (group password login disabled).
  - `crontab` and `Debian-exim` use `x`, indicating password state differs from the `*` convention used elsewhere in this file.
- **Dependencies**: Must stay aligned with `group` group names for Shadow suite consistency checks.
- **Integration role**: Exercises `useradd` behavior in an environment where both `group` and `gshadow` are present (realistic admin setup).
- **Risks**:
  - Inconsistency with `group` entries can cause validation or conversion tool issues.
  - Mixed `*`/`x` password markers may affect strict parsers or edge-case tests.
- **Study notes**: Confirm whether test intentionally covers handling of heterogeneous `gshadow` password markers.

## 3) [sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/passwd)

- **Purpose**: Baseline account database fixture (`name:passwd:UID:GID:GECOS:home:shell`).
- **Important symbols/config**:
  - Includes typical system users and a locked service user `Debian-exim` (`/bin/false`).
  - Contains `foo:x:1000:1000::/nonexistent:/bin/sh` as an existing regular user baseline.
- **Dependencies**:
  - Cross-file linkage to `group` via GID and to `shadow` for password aging/lock state.
- **Integration role**: Establishes preexisting UID space and account state before `useradd` command under test runs.
- **Risks**:
  - `foo` exists here but not in `shadow` (see next file), which is a deliberate or accidental inconsistency that can affect strict account validation paths.
  - UID allocation expectations depend on this exact content.
- **Study notes**: Check whether test is probing behavior with partially populated account databases (`passwd` entry without matching `shadow` entry).

## 4) [sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/shadow)

- **Purpose**: Password/aging fixture (`name:hash:lastchg:min:max:warn:inactive:expire:reserved`).
- **Important symbols/config**:
  - `root` has a real hash; most system accounts are `*` (non-login).
  - `Debian-exim` uses `!` (explicitly locked).
  - Standard aging defaults repeated (`0:99999:7` pattern).
  - No `foo` entry despite `foo` in `passwd`.
- **Dependencies**: Coupled to `passwd` user names; consumed by Shadow tools and PAM/account checks in test environment.
- **Integration role**: Provides realistic password-lock/aging state while testing `useradd` default-option behavior.
- **Risks**:
  - Missing `foo` shadow line can trigger warnings/errors in tools expecting full passwd-shadow parity.
  - Real hash material in fixtures is safe for tests but risky if copied outside controlled contexts.
- **Study notes**: Verify whether assertions intentionally rely on passwd/shadow mismatch handling versus pure `useradd -D` output behavior.

