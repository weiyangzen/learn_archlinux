# Research: sources/base-system/networkmanager/src/libnm-log-core/nm-logging.c

Source group: `group-004042-43af38832437`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/libnm-log-core/README.md`
- Purpose: Defines `libnm-log-core` as one concrete logging implementation for the forward-declared logging API from `libnm-glib-aux`.
- Important symbols/configuration: Mentions two implementations: `libnm-log-core` and `libnm-log-null`; this one targets daemon logging to syslog/journald.
- Dependencies: Conceptual dependency on callers using `libnm-glib-aux` logging API and linking a backend implementation.
- Integration role: Explains link-time contract: any consumer using logging symbols must link one backend library.
- Risks: If no backend is linked, unresolved symbols at final link; wrong backend choice can silently change runtime logging behavior.
- Study notes: This README captures architecture intent more than behavior; pair with `meson.build` and `nm-logging.c` for actual implementation.

### FILE: `sources/base-system/networkmanager/src/libnm-log-core/meson.build`
- Purpose: Builds `libnm-log-core` as a static library.
- Important symbols/configuration: `static_library('nm-log-core', sources: 'nm-logging.c')`.
- Dependencies: `libsystemd_dep` and `glib_dep`; include paths `src_inc`, `top_inc`.
- Integration role: Produces the selectable logging backend object linked into daemon/binaries needing real logging.
- Risks: `libsystemd_dep` implies journald-capable build surface; misconfigured deps/includes can break backend selection/compile.
- Study notes: Single-source static target means most behavior is centralized in `nm-logging.c`.

### FILE: `sources/base-system/networkmanager/src/libnm-log-core/nm-logging.c`
- Purpose: Implements runtime logging configuration, enablement checks, and log emission to GLib/syslog/journald.
- Important symbols/configuration:
  - Global state: `gl` (`Global`) and `gl_main` (`GlobalMain`), plus `_nm_logging_enabled_state[_LOGL_N_REAL]`.
  - Backend enum: `LOG_BACKEND_GLIB`, `LOG_BACKEND_SYSLOG`, `LOG_BACKEND_JOURNAL`.
  - Domain map: `domain_desc[]` and combined aliases (`ALL`, `DEFAULT`, `DHCP`, `IP`).
  - Threading model: main-thread-only config paths; logging paths can lock via `G_LOCK_DEFINE_STATIC(log)`.
  - Setup/init APIs: `nm_logging_setup()`, `nm_logging_init()`, `nm_logging_domains_to_string()`, `nm_logging_get_level()`.
  - Emission core: `_nm_log_impl()`; structured journald fields include `NM_LOG_LEVEL`, `NM_LOG_DOMAINS`, `TIMESTAMP_*`, code location, optional device/connection metadata.
  - Safety nuance: `LOGD_VPN_PLUGIN` protected from DEBUG/TRACE when broad domains are enabled.
- Dependencies:
  - GLib (`GError`, `GString`, atomics, log handler APIs, assertions).
  - libc/syslog (`syslog`, `openlog`, `errno` handling, `dlfcn.h` included though not used in shown code).
  - Optional systemd journal API under `#if SYSTEMD_JOURNAL`.
  - Internal helpers from `libnm-glib-aux` (`nm-logging-base`, time/string utilities).
- Integration role:
  - Serves as concrete backend implementation for shared logging macros/API declared elsewhere.
  - Hooks GLib logging through `g_log_set_handler(...)` after init so framework logs route consistently.
  - Provides runtime reconfiguration path for level/domain filters, including CLI/config driven updates.
- Risks:
  - Concurrency correctness depends on callers honoring `mt_require_locking`/main-thread expectations.
  - Small race is acknowledged: message can still emit after logging is disabled.
  - Fixed-size `_all_logging_domains_to_str[273]` requires manual resize when domain list changes (assert guards catch mismatch in debug/assert builds).
  - Backend fallback behavior depends on `SYSTEMD_JOURNAL` compile flag and runtime config validity.
  - Syslog identifier validation is strict; invalid identifiers would assert.
- Study notes:
  - Read `nm_logging_setup()` carefully for domain parsing semantics (`LEVEL`, `DOMAIN:LEVEL`, `_LOGL_KEEP`).
  - `_nm_log_impl()` is the best entry point to understand emitted format/metadata across backends.
  - `nm_log_handler()` shows how third-party GLib logs are normalized into NM backend output.

### FILE: `sources/base-system/networkmanager/src/libnm-log-core/nm-logging.h`
- Purpose: Public interface/macros for NetworkManager logging, including fast-path enablement checks and convenience log wrappers.
- Important symbols/configuration:
  - Backend config strings: `NM_LOG_CONFIG_BACKEND_{DEBUG,SYSLOG,JOURNAL}`.
  - Core macros: `nm_log_*`, `nm_log`, `_nm_log`, `_nm_log_mt`, `nm_log_ptr`, `nm_log_obj`.
  - Enablement APIs/macros: `_nm_logging_enabled_lockfree`, `_nm_logging_enabled_locking`, `nm_logging_enabled_mt`, `nm_logging_enabled`.
  - Exported state: `extern NMLogDomain _nm_logging_enabled_state[_LOGL_N_REAL]`.
  - Lifecycle APIs: `nm_logging_setup`, `nm_logging_init`, `nm_logging_syslog_enabled`.
- Dependencies:
  - Forward types/enums from `libnm-glib-aux/nm-logging-fwd.h`.
  - Utility macros/assertions expected from broader NM headers (`NM_THREAD_SAFE_ON_MAIN_THREAD`, obfuscation macros, etc.).
- Integration role:
  - Defines the call contract used broadly across NM code: cheap pre-check before formatting/logging.
  - Centralizes call-site capture (`__FILE__`, `__LINE__`, optional function symbol) and pointer-obfuscation formatting policy.
- Risks:
  - Macro-heavy API can hide side effects and threading assumptions.
  - `nm_logging_enabled` behavior changes with `NM_THREAD_SAFE_ON_MAIN_THREAD`; misuse in worker threads can bypass required locking.
  - `_NM_LOG_FUNC` currently `NULL`, so function-name metadata is disabled unless changed.
- Study notes:
  - Understand `nm_log()` short-circuit behavior: expensive format args are only evaluated when enabled.
  - Compare `_nm_log_ptr` vs `nm_log_ptr`: debug levels include obfuscated pointer token; non-debug path omits pointer by design.



