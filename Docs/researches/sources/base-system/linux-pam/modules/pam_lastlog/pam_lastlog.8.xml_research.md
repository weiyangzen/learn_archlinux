# Research: sources/base-system/linux-pam/modules/pam_lastlog/pam_lastlog.8.xml

Source group: `group-003732-8b4cb13217df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_lastlog/README.xml`
- **Purpose**: DocBook wrapper that assembles module README content by XIncluding selected sections from `pam_lastlog.8.xml`.
- **Important symbols/config**: Uses `xi:include` with `xpointer(id(...))` targets (`name`, `description`, `options`, `examples`, `author`).
- **Dependencies**: DocBook 5 + XInclude-capable tooling (`xmllint`/`xsltproc` in build flow).
- **Integration role**: Keeps README and man-page content synchronized from a single source.
- **Risks**: Broken section IDs in `pam_lastlog.8.xml` would silently degrade generated docs.
- **Study notes**: This file is composition-only; authoritative behavioral docs live in `pam_lastlog.8.xml`.

## FILE: `sources/base-system/linux-pam/modules/pam_lastlog/meson.build`
- **Purpose**: Generic per-module Meson recipe used by many PAM modules; for this directory (`module == 'pam_lastlog'`) it builds/install docs, man page, module `.so`, and tests.
- **Important symbols/config**:
- `module = fs.name(meson.current_source_dir())` drives per-module branching.
- `if module == 'pam_lastlog': if not enable_pam_lastlog subdir_done(); pam_module_deps += [libutil]`.
- `shared_module(...)` emits `pam_lastlog.so` with `module.map` version script.
- Man/README generation uses DocBook validation (`xmllint`) and transforms (`xsltproc`), then HTML-to-text conversion via `browser`.
- Test hook: `test('dlopen ' + module, tst_dlopen, args: [pam_module])`.
- **Dependencies**: `libpam_internal_dep`, `libpam_dep`, `libutil`, doc toolchain binaries/variables provided by parent build.
- **Integration role**: Central build-time integration point connecting source, symbol export policy, docs, install paths, and smoke tests.
- **Risks**:
- Feature gating (`enable_pam_lastlog`) can exclude module unexpectedly in distro configs.
- Doc generation is tool-dependent; missing XML toolchain breaks build.
- Shared generic file means changes can affect many modules.
- **Study notes**: For pam_lastlog-specific behavior, only a small branch is relevant; most of file is shared scaffolding.

## FILE: `sources/base-system/linux-pam/modules/pam_lastlog/module.map`
- **Purpose**: Linker version script restricting exported symbols from the shared module.
- **Important symbols/config**: Exports only PAM service entry points:
- `pam_sm_acct_mgmt`
- `pam_sm_authenticate`
- `pam_sm_close_session`
- `pam_sm_open_session`
- `pam_sm_setcred`
- `local: *;` hides everything else.
- **Dependencies**: Consumed by linker via `-Wl,--version-script=...`.
- **Integration role**: Enforces ABI surface expected by PAM loader and reduces accidental symbol leakage.
- **Risks**: Missing an implemented entry point here would make that module type unavailable at runtime.

## FILE: `sources/base-system/linux-pam/modules/pam_lastlog/pam_lastlog.8.xml`
- **Purpose**: Canonical module manual (source for both man page and README fragments).
- **Important symbols/config**:
- Options: `debug`, `silent`, `never`, `nodate`, `nohost`, `noterm`, `nowtmp`, `noupdate`, `showfailed`, `inactive=<days>`, `unlimited`.
- `LASTLOG_UID_MAX` in `/etc/login.defs` controls UID cutoff for display/update/inactivity checks.
- Module types: `auth`/`account` for inactivity lockout; `session` for display/update.
- Return codes documented: `PAM_SUCCESS`, `PAM_SERVICE_ERR`, `PAM_USER_UNKNOWN`, `PAM_AUTH_ERR`, `PAM_IGNORE`.
- **Dependencies**: References PAM stack config (`pam.conf`, `pam.d`) and files (`/var/log/lastlog`).
- **Integration role**: Defines operator-facing contract and expected PAM stack usage.
- **Risks**: Misunderstanding `noupdate`/`nowtmp`/`inactive` semantics can cause audit/account-policy gaps.
- **Study notes**: This XML is the best quick map from config flags to runtime behavior before reading C.

## FILE: `sources/base-system/linux-pam/modules/pam_lastlog/pam_lastlog.c`
- **Purpose**: Implements PAM hooks for last-login display/update and inactivity-based lockout.
- **Important symbols/config**:
- Control flags: `LASTLOG_*` bitmask (`DATE/HOST/LINE/NEVER/QUIET/WTMP/BTMP/UPDATE/UNLIMITED`).
- Parsers: `_pam_auth_parse()` handles `inactive=`, `debug`, `silent`; `_pam_session_parse()` handles display/update flags.
- UID policy: `get_lastlog_uid_max()` parses `LASTLOG_UID_MAX` from `PATH_LOGIN_DEFS`.
- Core I/O: `last_login_open/read/write()` on `_PATH_LASTLOG`; optional failed-login reporting via `last_login_failed()` reading `_PATH_BTMP`.
- PAM entry points: `pam_sm_authenticate`, `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`, `pam_sm_setcred`.
- **Dependencies**:
- PAM APIs (`pam_get_user`, `pam_get_item`, `pam_info`, `pam_syslog`, `pam_modutil_*`).
- System/user DB + utmp/lastlog/wtmp + file locking + `logwtmp` (hence `libutil`).
- **Integration role**:
- `auth/account`: fail login with `PAM_AUTH_ERR` when inactivity exceeds threshold.
- `session open`: optionally show prior login + failed-attempt info, then update lastlog/wtmp.
- `session close`: writes logout wtmp entry if enabled.
- **Risks**:
- Inactivity check is partially fail-open (`PAM_IGNORE`) if lastlog unreadable/unopenable.
- `showfailed` scans entire `btmp` linearly; can be expensive on large logs.
- Sparse-file growth at high UIDs is mitigated by `LASTLOG_UID_MAX` and optional `unlimited`, but remains operationally sensitive.
- Locking retries are bounded; read path may proceed without lock after retries to avoid DoS, risking transient inconsistency.
- **Study notes**:
- Root (`uid==0`) is explicitly exempt from inactivity lockout.
- `PAM_SILENT` suppresses user messaging and disables failed-login display.
- Username length > `UT_NAMESIZE` triggers warning about potential matching inaccuracy.

## FILE: `sources/base-system/linux-pam/modules/pam_lastlog/tst-pam_lastlog`
- **Purpose**: Minimal shell smoke test that verifies module can be dynamically loaded.
- **Important symbols/config**: Calls shared test helper `../../tests/tst-dlopen` against `.libs/pam_lastlog.so`.
- **Dependencies**: Built module artifact in `.libs`, helper script in repo test tree.
- **Integration role**: Fast CI guard for load-time/link-time regressions.
- **Risks**: Does not validate runtime semantics (options, lockout logic, log I/O), only loadability.
- **Study notes**: Treat as ABI/symbol sanity check, not behavioral coverage.

