# Research: sources/base-system/sudo/plugins/sudoers/canon_path.c

Source group: `group-008320-9476f6e1bd41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/Makefile.in`
- **Purpose:** Autoconf-generated build script for the `sudoers` plugin subtree; builds plugin/library/binaries, runs regression+fuzz targets, installs runtime artifacts, and supports static-analysis tooling.
- **Important symbols/config:**  
  `PROGS` (`sudoers.la`, `visudo`, `sudoreplay`, `cvtsudoers`, `testsudoers`, `tsdump`), large object sets (`SUDOERS_OBJS`, `LIBPARSESUDOERS_OBJS`), hardening/sanitizer flags (`ASAN_*`, `PIE_*`, `HARDENING_*`), plugin install controls (`plugindir`, `shlib_enable`, `shlib_mode`, `LT_LDFLAGS`), and parser-generation controls (`DEVEL`, `GENERATED`, `FLEX`, `YACC`).
- **Dependencies:** Internal libs (`libsudo_util`, `libsudo_iolog`, `libsudo_eventlog`, optional `LIBLOGSRV`) plus system/network/LDAP/TLS libs via configure substitutions; build tools include `libtool`, `awk`, `sed`, `flex`, `yacc`, `cppcheck`, `splint`, `pvs-studio`.
- **Integration role:** Central orchestration point for sudoers plugin packaging lifecycle: compile/link, create parser sources in dev mode, install plugin and `sudoers.dist`, run parser/unit/fuzz regressions, and clean/distclean behavior.
- **Risks:** High conditional complexity (platform/config-dependent behavior), test/fuzz skips under cross-compile, and dual-mode parser generation (`DEVEL` vs pre-generated sources) can cause environment-specific drift.
- **Study notes:** Trace from target groups (`check`, `fuzz`, `install-*`) to understand CI/release flow; `LT_LDFLAGS` branch for `-no-install` materially changes plugin link/install behavior.

### `sources/base-system/sudo/plugins/sudoers/alias.c`
- **Purpose:** Alias storage and lifecycle management for parsed sudoers policy using a red-black tree keyed by `(name, type)`.
- **Important symbols/config:**  
  `alias_get/alias_put` (loop detection via `used` flag), `alias_add`, `alias_remove`, `alias_apply`, `alias_find_used`, recursive pruning via `alias_remove_recursive`, and helpers `alloc_aliases/free_aliases`, `alias_type_to_string`.
- **Dependencies:** `sudoers_parse_tree`/userspec/defaults/member structures from `sudoers.h` + `gram.h`; red-black tree API (`rbcreate/rbfind/rbinsert/rbdelete/rbapply`); refcounted strings (`sudo_rcstr_*`).
- **Integration role:** Parser/runtime support for defining, resolving, traversing, and garbage-collecting aliases; used to detect recursion and to separate referenced vs unused aliases.
- **Risks:** Correctness depends on callers always pairing `alias_get()` with `alias_put()`; missing `alias_put` can create false loop errors (`ELOOP`). Recursive alias removal can accumulate errors if tree operations fail mid-walk.
- **Study notes:** Focus on `errno` contracts (`EEXIST`, `ENOENT`, `ELOOP`) and how `alias_find_used` walks userspec/default bindings to classify alias reachability.

### `sources/base-system/sudo/plugins/sudoers/audit.c`
- **Purpose:** Implements the exported sudoers audit plugin (`struct audit_plugin sudoers_audit`) handling open/accept/reject/error/close/version hooks.
- **Important symbols/config:**  
  `audit_success`, `audit_failure_int`, `vaudit_failure/audit_failure`, `sudoers_audit_open`, `sudoers_audit_accept/reject/error/close`; global `audit_msg`; policy flags like `def_log_allowed`, `def_log_denied`, `def_ignore_*`, `def_log_subcmds`.
- **Dependencies:** Core sudoers context/eventlog APIs plus optional backends (`bsm_audit`, `linux_audit`, `solaris_audit`), and optional log-server client path (`SUDOERS_LOG_CLIENT`, `log_client.h`, `strlist.h`).
- **Integration role:** Bridges policy decisions into local event log, OS audit subsystems, and remote log server; also initializes debug and plugin runtime state in `open`.
- **Risks:** Mixed global/static state (`audit_msg`, `first`, persistent log-client details) is sensitive to lifecycle/order; behavior varies heavily with defaults flags, so errors may be suppressed or promoted depending on config.
- **Study notes:** Follow accept flow order: `audit_to_eventlog` -> `log_allowed` -> OS audit -> remote logging; rejection/error paths explicitly skip events originating from `sudoers_*` plugins to avoid recursion/noise.

### `sources/base-system/sudo/plugins/sudoers/boottime.c`
- **Purpose:** Cross-platform boot-time discovery helper (`get_boottime`) returning a `timespec`.
- **Important symbols/config:** Compile-time selection across Linux (`/proc/stat btime`), BSD/sysctl (`KERN_BOOTTIME`), `utmpx` (`getutxid`), `utmp` (`getutid`), or stub-false fallback.
- **Dependencies:** Platform headers/APIs (`sysctl`, utmp/utmpx, `/proc/stat` parsing), `sudo_strtonum`, and sudo debug/log macros.
- **Integration role:** Provides boot timestamp input for logic that must detect reboot boundaries (for example timestamp/session validity logic elsewhere in sudoers).
- **Risks:** Platform-dependent fidelity and parsing assumptions (`btime` line format); fallback branch returns false with no alternate strategy.
- **Study notes:** Linux path does strict positive integer parse; sysctl/utmp branches are clean API calls and likely less format-fragile.

### `sources/base-system/sudo/plugins/sudoers/bsm_audit.c`
- **Purpose:** BSM/OpenBSM/Solaris audit backend for accepted/denied sudo command events.
- **Important symbols/config:**  
  `audit_sudo_selected`, `bsm_audit_success`, `bsm_audit_failure`; event selector `sudo_audit_event` (`AUE_sudo`, Darwin fallback); `AUDIT_NOT_CONFIGURED` portability macro and `BSM_AUDIT_COMPAT` fallback paths.
- **Dependencies:** BSM libraries (`bsm/audit.h`, `libbsm`), token writers (`au_to_*`, `au_write`, `au_close`), and sudoers context for credential/tty metadata.
- **Integration role:** Called by `audit.c` when `HAVE_BSM_AUDIT` is enabled to emit kernel audit records for allow/deny actions.
- **Risks:** Many early failure exits; if failures occur after `au_open()`, cleanup paths rely on function flow and can be easy to miss in maintenance. Behavior differs across Solaris/FreeBSD/macOS compatibility branches.
- **Study notes:** Preselection (`au_preselect`) gates most work; records include subject token + exec args (+ error text on failure) + return token.

### `sources/base-system/sudo/plugins/sudoers/bsm_audit.h`
- **Purpose:** Public local header declaring BSM audit entry points used by sudoers audit integration.
- **Important symbols/config:** `bsm_audit_success(...)`, `bsm_audit_failure(...)`.
- **Dependencies:** `struct sudoers_context` and argument conventions from sudoers core headers.
- **Integration role:** Compile-time interface boundary between generic audit logic (`audit.c`) and BSM-specific implementation (`bsm_audit.c`).
- **Risks:** Minimal; signature drift between header and implementation would break build or silently miscompile on some toolchains.
- **Study notes:** Keep this header aligned if context/argument contracts evolve in plugin API.

### `sources/base-system/sudo/plugins/sudoers/canon_path.c`
- **Purpose:** Cached `realpath` wrapper with reference-counted cache entries, including negative-result caching.
- **Important symbols/config:**  
  Global cache `canon_cache`; `struct cache_item` (embedded `resolved` + `pathname`), `canon_path`, `canon_path_free`, `canon_path_free_cache`, `resolved_to_item` pointer conversion macro.
- **Dependencies:** `realpath`, `PATH_MAX`, `redblack` tree, sudo debug/warn APIs.
- **Integration role:** Reduces repeated canonicalization cost and stabilizes path comparisons across sudoers matching/evaluation code.
- **Risks:** Global cache has no locking (assumes non-concurrent access model), negative cache entries can become stale if filesystem changes, and lifetime is manual (callers must `canon_path_free` each returned pointer).
- **Study notes:** Empty input path is intentionally normalized to `"/"`; cache keeps one ownership ref, while each `canon_path()` success adds a caller ref.

