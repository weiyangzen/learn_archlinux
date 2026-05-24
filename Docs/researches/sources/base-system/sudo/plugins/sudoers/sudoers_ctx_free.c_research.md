# Research: sources/base-system/sudo/plugins/sudoers/sudoers_ctx_free.c

Source group: `group-008326-0321aac41d03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/set_perms.c`
- **Purpose:** Central uid/gid/supplementary-group privilege switching for sudoers, with push/pop semantics via a permission stack.
- **Important symbols/config:** `struct perm_state`, `perm_stack[16]`, `PERM_*` modes, `set_perms()`, `restore_perms()`, `rewind_perms()`, `runas_setgroups()`, `ID/OID` macros to avoid redundant syscalls.
- **Dependencies:** `sudoers_context`, gidlist refcount helpers, `timestamp_get_uid()`, sudoers file owner/mode helpers, platform uid/gid APIs (`setresuid`, AIX `setuidx`, `setreuid`, `seteuid`, fallback `setuid`).
- **Integration role:** Used broadly before sensitive file access, policy checks, timestamp ops, and runas transitions; cooperates with defaults like `def_preserve_groups`.
- **Risks/study notes:** Highly platform-branchy and security-critical; partial-failure paths can be subtle. Stack overflow/underflow is guarded but global static state is process-global (not thread-safe). Note special `PERM_SUDOERS` non-root euid workaround (`uid=1`) for NFS/group-readable sudoers edge case.

## FILE: `sources/base-system/sudo/plugins/sudoers/sethost.c`
- **Purpose:** Rebuilds `ctx->user.host/shost` and `ctx->runas.host/shost` from provided host/remote host (or local hostname fallback).
- **Important symbols/config:** `sudoers_sethost()`, short-host derivation by truncating at first `.`.
- **Dependencies:** `sudo_gethostname()`, `strdup/strndup`, `sudo_warnx`.
- **Integration role:** Normalizes host identity used by matching, logging, and NSS/SSSD lookups.
- **Risks/study notes:** Careful alias-free logic (`shost == host` shortcut) avoids double-free; OOM path logs and returns false.

## FILE: `sources/base-system/sudo/plugins/sudoers/solaris_audit.c`
- **Purpose:** Solaris BSM audit emitter for sudo success/failure events.
- **Important symbols/config:** `HAVE_SOLARIS_AUDIT`; `adt_sudo_common()`, `solaris_audit_success()`, `solaris_audit_failure()`.
- **Dependencies:** Solaris ADT APIs (`adt_start_session`, `adt_alloc_event`, `adt_put_event`), `env_get()`, `ctx->user.cmnd`.
- **Integration role:** Builds and submits ADT `ADT_sudo` records with cwd/cmd/argv/env and optional error message.
- **Risks/study notes:** Uses static globals (`ah`, `event`, buffers) so not re-entrant/thread-safe. Command path may truncate (warns). Event cleanup is explicit; check all early-return paths when modifying.

## FILE: `sources/base-system/sudo/plugins/sudoers/solaris_audit.h`
- **Purpose:** Public declarations for Solaris audit entry points.
- **Important symbols/config:** `solaris_audit_success()`, `solaris_audit_failure()`.
- **Dependencies:** Forward-declared `struct sudoers_context`.
- **Integration role:** Interface boundary for Solaris-specific audit backend.
- **Risks/study notes:** Minimal header; behavior and guards live in `.c`.

## FILE: `sources/base-system/sudo/plugins/sudoers/sssd.c`
- **Purpose:** SSSD sudoers source implementation (`sudo_nss_sss`): fetches rules/defaults from SSSD and converts them into sudoers parse tree structures.
- **Important symbols/config:** `struct sudo_sss_handle`, DSO function pointers (`sss_sudo_send_recv*`, `sss_sudo_get_values`, etc.), `sudo_sss_open/query/getdefs/parse/close`, `sss_to_sudoers()`, `sss_rule_to_priv()`, `sudo_sss_check_user()`, `get_ipa_hostname()`.
- **Dependencies:** Runtime `libsss_sudo.so` loading (`sudo_dso_*`), LDAP conversion helpers (`sudo_ldap_role_to_priv`, `sudo_ldap_parse_option`), netgroup/group/user matchers, parse-tree APIs.
- **Integration role:** Plugs into NSS chain as `"sss"` source; provides both Defaults (`cn=defaults`) and command privilege rules.
- **Risks/study notes:** Many allocations/value arrays and ownership transitions; memory discipline is key. Netgroup filtering is done in sudo (SSSD limitation), so matching semantics here are security-relevant. Static defaults cache (`cached`) is process-global.

## FILE: `sources/base-system/sudo/plugins/sudoers/starttime.c`
- **Purpose:** Cross-platform `get_starttime(pid, timespec*)`.
- **Important symbols/config:** OS-specific compile branches: BSD `sysctl(KERN_PROC*)`, Solaris `/proc/*/psinfo`, Linux `/proc/*/stat` field 22, HP-UX `pstat_getproc`, GNU Hurd `task_info`, fallback unsupported.
- **Dependencies:** Platform kernel/process APIs, procfs parsing, `sysconf(_SC_CLK_TCK)` on Linux.
- **Integration role:** Supplies process start-time identity data for timestamp/session safety logic.
- **Risks/study notes:** Linux parser handles tricky `(comm)` field via last `)` scan; robust but brittle if kernel format assumptions drift. Verify caller expectations (relative tick-based starttime vs absolute clock sources).

## FILE: `sources/base-system/sudo/plugins/sudoers/strlcpy_unesc.c`
- **Purpose:** `strlcpy`-style copy that unescapes backslash before non-space chars.
- **Important symbols/config:** `strlcpy_unescape()`.
- **Dependencies:** `isspace`.
- **Integration role:** Used when reconstructing shell-command args for matching/logging with preserved space semantics.
- **Risks/study notes:** Intentionally does not unescape escaped whitespace.

## FILE: `sources/base-system/sudo/plugins/sudoers/strlist.c`
- **Purpose:** Small string-list utility implementation with optional refcounted list container.
- **Important symbols/config:** `sudoers_string_alloc/free`, `str_list_alloc/free`, `refcnt`.
- **Dependencies:** STAILQ macros.
- **Integration role:** Reusable container for sudoers internals that need lightweight string queues.
- **Risks/study notes:** `str_list_free` decrements refcount; callers must follow ownership conventions.

## FILE: `sources/base-system/sudo/plugins/sudoers/strlist.h`
- **Purpose:** Declarations/types for `sudoers_string` and `sudoers_str_list`.
- **Important symbols/config:** Struct layouts compatible with STAILQ head fields + `refcnt`.
- **Dependencies:** Queue macros from includes at use sites.
- **Integration role:** Shared list type across parser/util code.
- **Risks/study notes:** ABI-sensitive if struct layout changes.

## FILE: `sources/base-system/sudo/plugins/sudoers/strvec_join.c`
- **Purpose:** Join NULL-terminated string vector with separator into one allocated string.
- **Important symbols/config:** `strvec_join(argv, sep, cpy)` with pluggable copy routine; default `strlcpy`/`sudo_strlcpy`.
- **Dependencies:** libc alloc/string; sudo warning helpers.
- **Integration role:** Builds `ctx->user.cmnd_args` and similar canonicalized argument strings.
- **Risks/study notes:** Strict overflow checks even after size precompute; returns `NULL` on internal inconsistency.

## FILE: `sources/base-system/sudo/plugins/sudoers/stubs.c`
- **Purpose:** Stubbed implementations for parser-linked tools (`visudo`, `cvtsudoers`) that don’t need full runtime behavior.
- **Important symbols/config:** Stubs for env tables, exemption, group plugin, interfaces, command path, eventlog init, shadow passwd iteration.
- **Dependencies:** Minimal sudoers + interfaces headers.
- **Integration role:** Link-time shims to satisfy symbols without policy execution.
- **Risks/study notes:** Behavior is intentionally reduced; avoid reusing in real policy path.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudo_ldap.h`
- **Purpose:** LDAP portability macros + common LDAP helper prototypes.
- **Important symbols/config:** Fallback macro definitions for LDAP opts/search APIs, `CHECK_STRLCPY/STRLCAT/LDAP_VCAT`, debug macros `DPRINTF1/2`, `LDAP_FOREACH`.
- **Dependencies:** LDAP headers/types and global `ldap_conf`.
- **Integration role:** Shared contract for LDAP backend and SSSD conversion helpers.
- **Risks/study notes:** Macro-heavy; side effects/order matter when arguments have expressions.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudo_ldap_conf.h`
- **Purpose:** LDAP config model and configuration API declarations.
- **Important symbols/config:** `struct ldap_config` (timeouts, TLS, SASL, URI/base lists, filters), `CONF_*` type tags, ssl mode constants.
- **Dependencies:** LDAP type `LDAP*`, STAILQ list.
- **Integration role:** Central schema consumed by LDAP parser/options setup.
- **Risks/study notes:** Adding new config data types requires synchronized parser/table updates (explicitly documented).

## FILE: `sources/base-system/sudo/plugins/sudoers/sudo_nss.c`
- **Purpose:** Build ordered sudoers source list from system NSS config (`nsswitch.conf`/`netsvc.conf`) or compile-time fallback.
- **Important symbols/config:** `sudo_read_nss()`, `sudo_nss_can_continue()`, `ret_if_found`, `ret_if_notfound`, `SUDO_NSS_CHECK_UNUSED`.
- **Dependencies:** availability of LDAP/SSSD, parse helpers (`sudo_parseln`), queue APIs.
- **Integration role:** Controls source precedence (`files`, `ldap`, `sss`) and stop/continue semantics.
- **Risks/study notes:** Static queue is reused; duplicate insertion guarded. Only first matching sudoers line is parsed.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudo_nss.h`
- **Purpose:** Defines `struct sudo_nss` interface for sudoers sources.
- **Important symbols/config:** function pointer vtable (`open/close/parse/query/getdefs/innetgr`), continuation flags.
- **Dependencies:** parse-tree/context/passwd declarations.
- **Integration role:** Common abstraction implemented by file/LDAP/SSSD backends.
- **Risks/study notes:** Comment notes some fields should ideally be private.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudo_printf.c`
- **Purpose:** Sudoers-side `sudo_printf` implementation with optional tty preference.
- **Important symbols/config:** `sudo_printf_int()`, global function pointer `sudo_printf`.
- **Dependencies:** `_PATH_TTY`, conversion message types (`SUDO_CONV_*`), `vsnprintf/vasprintf`.
- **Integration role:** Plugin output channel compatible with sudo conversation API.
- **Risks/study notes:** Writes full formatted buffer in one `fwrite`; invalid message type sets `EINVAL`.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers.c`
- **Purpose:** Core sudoers policy lifecycle and command authorization flow.
- **Important symbols/config:** global `sudoers_ctx`, `sudoers_init`, `sudoers_check_cmnd`, `sudoers_validate_user`, `sudoers_list`, `sudoers_cleanup`, `set_cmnd*`, `open_sudoers`, runas setters, defaults reinit, `unlimit_nproc` (Linux), `format_iolog_path`.
- **Dependencies:** NSS sources, defaults engine, env subsystem, auth/check modules, timestamp, logging/audit, parser, permission switching.
- **Integration role:** Main orchestrator: deserialize frontend info, load policy sources/defaults, resolve command, enforce checks/auth, emit result back to frontend.
- **Risks/study notes:** Large stateful control flow with many side effects; re-entry path (`need_reinit`) is important for intercept mode. Permission transitions and environment rebuilding are security-critical hotspots.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers.exp`
- **Purpose:** Export symbol list for shared object build.
- **Important symbols/config:** `sudoers_policy`, `sudoers_io`, `sudoers_audit`, and selected group-cache APIs.
- **Dependencies:** Linker/export tooling.
- **Integration role:** Defines plugin ABI surface exposed to loader/consumers.
- **Risks/study notes:** Accidental symbol changes can break plugin loading/ABI compatibility.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers.h`
- **Purpose:** Primary internal header for sudoers plugin types, constants, and function declarations.
- **Important symbols/config:** `sudoers_context` (+ user/runas subcontexts), mode flags, `PERM_*`, validate/auth constants, parser/plugin settings initializers, extensive subsystem prototypes.
- **Dependencies:** sudo core headers (`sudo_plugin`, `sudo_eventlog`, `sudo_nss`, util, defaults/parse/logging).
- **Integration role:** Shared contract across nearly all sudoers source files.
- **Risks/study notes:** Security-sensitive constants and interfaces centralized here; changes have wide blast radius.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers.in`
- **Purpose:** Template/default sudoers policy file installed by build.
- **Important symbols/config:** default `root ALL=(ALL:ALL) ALL`, optional `secure_path`, `@includedir .../sudoers.d`, commented examples for aliases/defaults.
- **Dependencies:** Configure-time substitutions (`@...@` placeholders).
- **Integration role:** Baseline admin-facing policy starting point.
- **Risks/study notes:** Comments document security tradeoffs (env_keep, use_pty, intercept/log_subcmds); local distro patches often modify this.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers_cb.c`
- **Purpose:** Defaults-callback implementations that apply side effects when options change.
- **Important symbols/config:** `set_callbacks()`, `cb_fqdn`, `cb_runchroot`, `cb_umask`, eventlog callbacks, intercept callbacks, `sudoers_override_umask()`.
- **Dependencies:** DNS (`getaddrinfo`), eventlog setters, command resolution/status, defs table (`sudo_defs_table`), timestamp/iolog callbacks.
- **Integration role:** Binds parsed Defaults entries to runtime behavior updates.
- **Risks/study notes:** Host resolution can fail and alter policy evaluation. Callback ordering matters when defaults are layered across sources.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers_ctx_free.c`
- **Purpose:** Deep cleanup of `struct sudoers_context`.
- **Important symbols/config:** `sudoers_ctx_free()` handles passwd/group refcounts, host/shost alias-aware frees, command/env-related strings, then `memset`.
- **Dependencies:** pw/gr/gidlist ref helpers, `canon_path_free`.
- **Integration role:** Used in plugin cleanup/fatal paths to prevent leaks/stale refs.
- **Risks/study notes:** Correct alias checks (`shost != host`, `ttypath` vs `tty`) prevent double-free.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers_debug.c`
- **Purpose:** Debug subsystem registration/deregistration and flag parsing for sudoers.
- **Important symbols/config:** `sudoers_subsystem_names`, `sudoers_subsystem_ids[]`, `sudoers_debug_register/parse_flags/deregister`, static instance/refcount.
- **Dependencies:** generic sudo debug framework.
- **Integration role:** Enables subsystem-scoped debug logs across plugin components.
- **Risks/study notes:** Refcounted registration; mismatched register/deregister calls can leak debug instances.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers_debug.h`
- **Purpose:** Debug subsystem ID macros and debug API declarations.
- **Important symbols/config:** `SUDOERS_DEBUG_*` macros mapped via `sudoers_subsystem_ids[]`.
- **Dependencies:** `sudo_debug.h`.
- **Integration role:** Common debug category access for all sudoers sources.
- **Risks/study notes:** Subsystem index ordering must stay aligned with `.c` name array.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers_hooks.c`
- **Purpose:** Environment hook bridge so libc/env operations use sudoers private environment copy.
- **Important symbols/config:** `sudoers_hook_getenv/putenv/setenv/unsetenv`, internal `sudo_setenv_nodebug`, recursion guards (`in_progress`).
- **Dependencies:** env subsystem APIs (`env_get`, `sudo_putenv_nodebug`, etc.), locale state (`sudoers_getlocale`, `def_sudoers_locale`).
- **Integration role:** Keeps plugin environment handling consistent and avoids recursive debug/logging loops.
- **Risks/study notes:** Locale-specific getenv override (`LANG/LC_*`) is deliberate for gettext behavior; hook recursion guard is critical.

## FILE: `sources/base-system/sudo/plugins/sudoers/sudoers_version.h`
- **Purpose:** Documents major sudoers grammar evolution and defines current grammar version constant.
- **Important symbols/config:** `SUDOERS_GRAMMAR_VERSION 50`.
- **Dependencies:** none beyond include guards.
- **Integration role:** Version marker for parser/format compatibility logic and tooling.
- **Risks/study notes:** Historical list is curated for major grammar changes only (not all Defaults additions).

