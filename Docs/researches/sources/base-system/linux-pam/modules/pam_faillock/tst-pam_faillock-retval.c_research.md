# Research: sources/base-system/linux-pam/modules/pam_faillock/tst-pam_faillock-retval.c

Source group: `group-003725-d66ce6ff0dc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/README.xml`
- **Purpose**: DocBook wrapper that assembles module documentation by XIncluding sections from `pam_faillock.8.xml`.
- **Important symbols/config**: XInclude `xpointer(id(...))` pulls `name`, `description`, `options`, `notes`, `examples`, `author`.
- **Dependencies**: Requires DocBook/XInclude processing in build (`xsltproc`/`xmllint` flow from Meson).
- **Integration role**: Source for generated module README text/html artifacts.
- **Risks**: Tight coupling to XML IDs in `pam_faillock.8.xml`; ID drift breaks doc generation.
- **Study notes**: Treat as composition glue, not authoritative content.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/faillock.8.xml`
- **Purpose**: Man page for `faillock(8)` CLI (inspect/reset per-user failure tally files).
- **Important symbols/config**: Options `--conf`, `--dir`, `--user`, `--reset`; default config `/etc/security/faillock.conf`; default tally dir `/var/run/faillock`.
- **Dependencies**: Conceptually depends on `pam_faillock.so` data format and `faillock.conf`.
- **Integration role**: User/admin interface contract for CLI behavior.
- **Risks**: Docs say default path precedence; code changes must preserve this order to avoid mismatch.
- **Study notes**: Cross-check with `main.c` and `faillock_config.c` for real precedence and error behavior.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/faillock.c`
- **Purpose**: Shared low-level tally file I/O used by module and CLI.
- **Important symbols/config**:
  - `open_tally(dir,user,uid,create)`: path build, optional dir create, `flock`, ownership/perms fix.
  - `read_tally()`: chunked reads into dynamic array (`CHUNK_SIZE`, `MAX_RECORDS=1024`).
  - `update_tally()`: write bounded record set and truncate.
- **Dependencies**: `pam_modutil_read/write`, POSIX FS APIs, `faillock.h` struct layout.
- **Integration role**: Canonical persistence layer for failure records.
- **Risks**:
  - Path defense only checks `"../"` substring (minimal hardening).
  - Record cap truncates history silently beyond 1024.
  - Uses file locking but still assumes sane filesystem semantics.
- **Study notes**: Core invariants are record size consistency and lock-before-read/write.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/faillock.conf`
- **Purpose**: Shipped example/default config template (commented options).
- **Important symbols/config**: `dir`, `audit`, `silent`, `no_log_info`, `local_users_only`, `deny`, `fail_interval`, `unlock_time`, `even_deny_root`, `root_unlock_time`, `admin_group`.
- **Dependencies**: Parsed by `read_config_file`/`set_conf_opt`.
- **Integration role**: Baseline operator guidance and vendor-installed config.
- **Risks**: Misconfiguration of `unlock_time=0/never` can create DoS-friendly permanent lockouts.
- **Study notes**: Comments document security tradeoffs better than many runtime logs.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/faillock.conf.5.xml`
- **Purpose**: Man page for config file semantics.
- **Important symbols/config**: Same options as template plus `nodelay`; defines parser format (`name = value`, `#` comments, whitespace ignored).
- **Dependencies**: References `faillock(8)`, `pam_faillock(8)`, PAM stack docs.
- **Integration role**: Authoritative policy documentation for admins.
- **Risks**: Warns `/var/run/faillock` may be volatile across reboot; persistence requires custom `dir`.
- **Study notes**: Explicitly documents side effects (`local_users_only` excludes centralized users and CLI tracking).

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/faillock.h`
- **Purpose**: Public internal header defining on-disk tally record format and I/O APIs.
- **Important symbols/config**:
  - `struct tally` fixed 64-byte record (`source[52]`, `status`, `time`).
  - Status flags: `TALLY_STATUS_VALID`, `TALLY_STATUS_RHOST`, `TALLY_STATUS_TTY`.
  - `FAILLOCK_DEFAULT_TALLYDIR`.
- **Dependencies**: Used by module, CLI, config helper code.
- **Integration role**: ABI contract for tally file layout across components.
- **Risks**: Struct changes are data compatibility breaks.
- **Study notes**: `source` may be non-NUL-terminated by design; consumers must size-bound reads/prints.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/faillock_config.c`
- **Purpose**: Config file loading and option assignment for module/CLI.
- **Important symbols/config**:
  - `read_config_file()`: parse loop, supports default and vendor fallback config path.
  - `set_conf_opt()`: validates and applies each key.
  - `get_tally_dir()`: resolves `opts->dir` or default.
- **Dependencies**: PAM logging (`pam_vsyslog`/`pam_syslog`), `faillock_config.h` flags/options, compile-time `SCONFIG_DIR`/`VENDOR_SCONFIG_DIR`.
- **Integration role**: Shared policy ingestion layer ensuring consistent CLI and module semantics.
- **Risks**:
  - Unknown keys only log error; system continues with partial config.
  - Invalid numeric values degrade to previous/default values, which may surprise operators.
- **Study notes**: Parsing is permissive and resilient; precedence is “defaults -> config file -> command/module args”.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/faillock_config.h`
- **Purpose**: Option model and flags for runtime behavior.
- **Important symbols/config**:
  - Flags: `DENY_ROOT`, `AUDIT`, `SILENT`, `NO_LOG_INFO`, `UNLOCKED`, `LOCAL_ONLY`, `NO_DELAY`.
  - `MAX_TIME_INTERVAL` (7 days cap).
  - `struct options` includes action, thresholds/timers, identity/admin state, and CLI-specific fields.
- **Dependencies**: Consumed by `pam_faillock.c`, `main.c`, config parser.
- **Integration role**: Shared state contract across parsing, auth/account logic, and output paths.
- **Risks**: Mixed concerns in one struct (module + CLI fields) can invite accidental coupling.
- **Study notes**: Track lifecycle fields (`now`, `failures`, `latest_time`, `fatal_error`) to understand lock decisions.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/main.c`
- **Purpose**: `faillock` executable entrypoint (display/reset records per user or all users).
- **Important symbols/config**:
  - `args_parse()` handles `--conf`, `--dir`, `--user`, `--reset`, `--legacy-output`.
  - `do_user()` reads/resets one user tally.
  - `do_allusers()` scans tally dir and runs per-file user handling.
  - Two output modes: new tabular and legacy `pam_tally2`-style.
- **Dependencies**: `faillock.c` I/O helpers, `faillock_config.c`, passwd db (`getpwnam`), optional `libaudit`.
- **Integration role**: Operational admin tool for investigation and manual unlock/reset.
- **Risks**:
  - Directory iteration assumes filenames map to usernames; stale/non-user files produce errors.
  - Reset path truncates files directly; auditing only when libaudit is present.
- **Study notes**: Return codes are intentionally granular for scripting/troubleshooting.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/meson.build`
- **Purpose**: Build/install rules for PAM modules generally; includes `pam_faillock` specifics.
- **Important symbols/config**:
  - For `pam_faillock`: module sources add `faillock.c`, `faillock_config.c`; deps add `libaudit`.
  - Builds executable `faillock` from `main.c + shared sources`.
  - Installs `faillock.conf`, man pages (`pam_faillock.8`, `faillock.8`, `faillock.conf.5`), README-derived docs.
- **Dependencies**: Meson, xmllint/xsltproc/docbook rng, libpam internals, libaudit.
- **Integration role**: Declares packaging surface (shared module, helper binary, docs, config).
- **Risks**: Documentation generation is part of build pipeline; XML/schema issues can fail builds.
- **Study notes**: Module directory name drives conditional blocks (`module == 'pam_faillock'`).

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/module.map`
- **Purpose**: Linker version script controlling exported symbols of `pam_faillock.so`.
- **Important symbols/config**: Exports only `pam_sm_acct_mgmt`, `pam_sm_authenticate`, `pam_sm_setcred`; all else local.
- **Dependencies**: Consumed via `-Wl,--version-script=` in Meson.
- **Integration role**: Enforces PAM module ABI surface and hides internal helpers.
- **Risks**: Missing required entrypoints would break PAM loading; extra exports avoided.
- **Study notes**: Confirms module implements `auth` and `account` flows, trivial `setcred`.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/pam_faillock.8.xml`
- **Purpose**: Man page for PAM module behavior and stack placement.
- **Important symbols/config**:
  - Action modes: `preauth`, `authfail`, `authsucc`.
  - Config override `conf=...`; other policy options primarily via `faillock.conf`.
  - Documents return values and security notes (user enumeration leakage, account-phase reset guard).
- **Dependencies**: PAM stack semantics, `faillock.conf`, `faillock` CLI.
- **Integration role**: Primary integration guide for `/etc/pam.d/*` policy authors.
- **Risks**: Wrong stack ordering causes non-consecutive counting or unintended resets/locks.
- **Study notes**: Examples are critical for understanding why `auth` and `account` phases may both include module calls.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/pam_faillock.c`
- **Purpose**: Core PAM module implementation for counting failures, locking, unlocking, and messaging.
- **Important symbols/config**:
  - `args_parse()` initializes defaults and applies config/arg overrides.
  - `get_pam_user()` resolves user/uid/admin status (+ optional `admin_group`).
  - `check_tally()` computes recent failures in `fail_interval`, enforces `deny` and timed unlock.
  - `write_tally()` records failed attempt source (`RHOST`/`TTY`/service), logs/audits lock events.
  - `reset_tally()` clears records on successful auth/account path.
  - Entry points: `pam_sm_authenticate`, `pam_sm_acct_mgmt`, `pam_sm_setcred`.
- **Dependencies**: PAM APIs (`pam_get_user`, `pam_set_data`, `pam_info`), `pam_modutil`, optional `libaudit`, shared tally/config code.
- **Integration role**: Enforcement engine used in live authentication stacks.
- **Risks**:
  - `preauth` without `silent` can leak account-existence signal (documented).
  - Admin/root handling depends on `even_deny_root` and timer knobs; bad policy can lock privileged access.
  - If storage dir is volatile (`/var/run`), reboot resets lock state.
- **Study notes**: Key control-flow is action-based switch in `pam_sm_authenticate`; `pam_set_data` marker prevents account-only services from clearing counters.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/tst-pam_faillock`
- **Purpose**: Minimal shell smoke test to ensure module shared object can be `dlopen`ed.
- **Important symbols/config**: Calls common test helper `../../tests/tst-dlopen .libs/pam_faillock.so`.
- **Dependencies**: Build output location and shared test harness.
- **Integration role**: Fast loader sanity check in test suite.
- **Risks**: Does not validate functional lock logic.
- **Study notes**: Useful as earliest failure detector for linkage/export problems.

## FILE: `sources/base-system/linux-pam/modules/pam_faillock/tst-pam_faillock-retval.c`
- **Purpose**: Functional test of PAM return-value behavior around lock/unlock timing.
- **Important symbols/config**:
  - Dynamically writes temp `service` and `conf` files.
  - Config uses `deny=2`, `unlock_time=5`, `root_unlock_time=5`.
  - Simulates successful auth, then repeated failures, then timed unlock after `sleep(6)`.
- **Dependencies**: PAM test APIs (`pam_start_confdir` etc.), `pam_permit`/`pam_debug` modules, `LTDIR` test build layout.
- **Integration role**: Regression coverage for key semantics (`PAM_PERM_DENIED`, `PAM_AUTH_ERR`, recovery timing).
- **Risks**:
  - Time-based sleep can be flaky under heavy CI load.
  - Test hardcodes user `"root"` and unlinks file named `"root"` in cwd (intentional tally cleanup but brittle if naming conflicts).
- **Study notes**: Good executable specification of intended stack ordering and lock lifecycle.

