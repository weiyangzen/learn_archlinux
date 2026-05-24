# Research: sources/base-system/linux-pam/libpam/pam_modutil_check_user.c

Source group: `group-003702-078de46e5643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/libpam/libpam.map`
- **Purpose:** Linker version script controlling exported ABI symbols for `libpam`.
- **Important symbols/config:** Defines versioned symbol sets (`LIBPAM_1.0`, `LIBPAM_EXTENSION_*`, `LIBPAM_MODUTIL_*`, `LIBPAM_1.4`) and hides all others via `local: *;`.
- **Dependencies:** Consumed by linker (`--version-script`) during shared library build.
- **Integration role:** Preserves backward compatibility while allowing new APIs to be added in new symbol versions.
- **Risks:** Mis-versioning or removing symbols breaks runtime ABI for PAM-aware apps/modules.
- **Study notes:** Track when symbols were introduced; `pam_start_confdir` and newer modutil helpers are explicitly version-gated.

### `sources/base-system/linux-pam/libpam/meson.build`
- **Purpose:** Build definition for `libpam` shared library.
- **Important symbols/config:** `libpam_src` file list, `libpam_version = '0.85.1'`, version-script wiring, compile defs (`DEFAULT_MODULE_PATH`, `LIBPAM_COMPILE`), pkg-config generation.
- **Dependencies:** `libpam_internal_dep`, `libaudit`, `libeconf`, `libdl`, `libintl`.
- **Integration role:** Central build orchestration tying source compilation, ABI script enforcement, install, and dependency metadata.
- **Risks:** Source list drift or mismatched link deps can silently drop functionality or break optional features.
- **Study notes:** `link_depends` + `--version-script` means ABI surface is intentionally curated, not “all non-static symbols.”

### `sources/base-system/linux-pam/libpam/pam.pc.in`
- **Purpose:** Template for installed `pam.pc` pkg-config metadata.
- **Important symbols/config:** Publishes include dir (`Cflags`) and link flags (`-lpam`) with configured prefix/libdir.
- **Dependencies:** Consumed by downstream build systems via pkg-config.
- **Integration role:** Standard discovery path for developers linking PAM-aware software.
- **Risks:** Wrong include/lib paths misconfigure consumers; URL is informational only.
- **Study notes:** Minimal surface: only `-lpam`, no transitive libs exported here.

### `sources/base-system/linux-pam/libpam/pam_account.c`
- **Purpose:** Public API entry for account management (`pam_acct_mgmt`).
- **Important symbols/config:** Guards null handle and “called from module” misuse; dispatches to `_pam_dispatch(..., PAM_ACCOUNT)`.
- **Dependencies:** `pam_private.h`, dispatch engine.
- **Integration role:** Thin wrapper from API call into module stack execution.
- **Risks:** None complex here; behavior correctness entirely depends on dispatcher/handlers.
- **Study notes:** Pattern matches other simple API wrappers (`session`, `setcred`, etc.).

### `sources/base-system/linux-pam/libpam/pam_audit.c`
- **Purpose:** Linux Audit integration for PAM transaction outcomes.
- **Important symbols/config:** `_pam_auditlog`, `_pam_audit_end`, `pam_modutil_audit_write`; maps PAM actions to audit record types; tracks `PAMAUDIT_LOGGED`.
- **Dependencies:** `libaudit` when `HAVE_LIBAUDIT`; syslog fallback/error reporting.
- **Integration role:** Called from dispatcher/end to emit authentication/session/account/password-change audit events.
- **Risks:** Audit open/log failures can escalate to `PAM_SYSTEM_ERR`; errno normalization around libaudit negative codes is delicate.
- **Study notes:** Includes “unknown user / fake stack” end-of-life audit path and grantor-module list enrichment.

### `sources/base-system/linux-pam/libpam/pam_auth.c`
- **Purpose:** Public auth APIs `pam_authenticate` and `pam_setcred`.
- **Important symbols/config:** Uses timer/sanitize cycle for auth flow; `pam_setcred` defaults flags to `PAM_ESTABLISH_CRED`; optional Prelude alert emission.
- **Dependencies:** Dispatcher, delay/sanitize helpers, optional Prelude.
- **Integration role:** Main frontend for authentication and credential setup stack execution.
- **Risks:** `PAM_INCOMPLETE` resume semantics must be honored by caller; incorrect flag handling changes credential behavior.
- **Study notes:** Authentication path intentionally normalizes timing on failure.

### `sources/base-system/linux-pam/libpam/pam_data.c`
- **Purpose:** Module-private key/value storage on `pam_handle_t`.
- **Important symbols/config:** `pam_set_data`, `pam_get_data`, `_pam_free_data`; linear linked-list lookup by name.
- **Dependencies:** `pam_private.h`, allocator/syslog.
- **Integration role:** Shared state channel across modules within one PAM transaction.
- **Risks:** Linear lookup cost; caller-provided cleanup callbacks must be safe/idempotent.
- **Study notes:** Access restricted to module context (`__PAM_FROM_APP` blocked).

### `sources/base-system/linux-pam/libpam/pam_delay.c`
- **Purpose:** Failure-delay mechanism to reduce timing attack value.
- **Important symbols/config:** `_pam_start_timer`, `_pam_await_timer`, `pam_fail_delay`; pseudo-randomized delay around requested base; optional `getrandom`.
- **Dependencies:** time/select/getrandom.
- **Integration role:** Used by auth/chauthtok flows to normalize failure timing and support app-defined delay callbacks.
- **Risks:** RNG fallback is non-cryptographic (intentional); callback pointer type-punning is brittle C idiom.
- **Study notes:** Delay function is invoked even for zero delay to communicate status.

### `sources/base-system/linux-pam/libpam/pam_dispatch.c`
- **Purpose:** Core module stack execution engine and control-flow interpreter.
- **Important symbols/config:** `_pam_dispatch_aux`, `_pam_dispatch`; action model (`ok/done/bad/die/reset/jump`), cached chain freezing, substack state, `PAM_INCOMPLETE` resume.
- **Dependencies:** Handler tables from `pam_handlers.c`, token/action mappings, optional audit hook.
- **Integration role:** Central runtime that applies PAM config semantics to module return codes.
- **Risks:** High complexity area; subtle bugs in jump/substack/cache logic can change auth policy outcomes.
- **Study notes:** Grantor tracking feeds audit; setcred/close_session may replay frozen auth/session chain decisions.

### `sources/base-system/linux-pam/libpam/pam_dynamic.c`
- **Purpose:** Thin wrappers over dynamic loader operations.
- **Important symbols/config:** `_pam_dlopen`, `_pam_dlsym`, `_pam_dlclose`, `_pam_dlerror`.
- **Dependencies:** `dlopen(3)`/`dlsym(3)`.
- **Integration role:** Indirection layer used by handler loader.
- **Risks:** No safety checks here; caller must validate handles/symbols.
- **Study notes:** Keeps loader calls centralized for portability/instrumentation.

### `sources/base-system/linux-pam/libpam/pam_end.c`
- **Purpose:** Teardown API `pam_end` for full PAM transaction cleanup.
- **Important symbols/config:** Calls audit end, frees module data/handlers/env, overwrites sensitive strings/tokens, drops handle.
- **Dependencies:** cleanup helpers across libpam.
- **Integration role:** Security-critical lifecycle endpoint ensuring secrets are wiped.
- **Risks:** Cleanup ordering matters (modules freed after data callbacks); missed wipe leaks sensitive memory.
- **Study notes:** Explicit scrubbing of authtok, oldauthtok, xauth payload, prompt/user/service fields.

### `sources/base-system/linux-pam/libpam/pam_env.c`
- **Purpose:** Internal PAM environment store and public env APIs.
- **Important symbols/config:** `_pam_make_env`, `_pam_drop_env`, `pam_putenv`, `pam_getenv`, `pam_getenvlist`; chunked list growth and duplicate-copy export.
- **Dependencies:** internal env struct, string/memory utilities.
- **Integration role:** Per-transaction environment attached to `pam_handle_t` for modules/apps.
- **Risks:** Manual array management/memmove paths are error-prone; corruption checks exist but recovery is limited.
- **Study notes:** Deletion syntax is `NAME` (no `=`); set syntax is `NAME=VALUE`.

### `sources/base-system/linux-pam/libpam/pam_get_authtok.c`
- **Purpose:** Prompting/retrieval helpers for authentication tokens.
- **Important symbols/config:** `pam_get_authtok`, `pam_get_authtok_noverify`, `pam_get_authtok_verify`; handles `use_first_pass`, `use_authtok`, `authtok_type`, dual-entry verification.
- **Dependencies:** conversation APIs (`pam_prompt`), item store (`pam_get_item`/`pam_set_item`), i18n text.
- **Integration role:** Standardized password/token UX and policy behavior for modules.
- **Risks:** Conversation failures and retry states (`PAM_TRY_AGAIN`) are easy to mishandle in module code.
- **Study notes:** In `PAM_CHAUTHTOK`, verification state tracked via `pamh->authtok_verified`.

### `sources/base-system/linux-pam/libpam/pam_handlers.c`
- **Purpose:** Parse PAM config, build handler chains, and load module symbols.
- **Important symbols/config:** `_pam_parse_conf_file`, `_pam_load_conf_file`, `_pam_init_handlers`, `_pam_add_handler`, `_pam_load_module`, `_pam_free_handlers`; supports `include`/`substack`, control flags, `other` fallback.
- **Dependencies:** tokenizer/control parser, dynamic loader wrappers, filesystem config layout constants.
- **Integration role:** Converts config text into executable handler graph consumed by dispatcher.
- **Risks:** Parsing and include recursion are security-sensitive; malformed configs intentionally install fail handlers.
- **Study notes:** Relative module names are prefixed with `DEFAULT_MODULE_PATH`; `$ISA` expansion is supported.

### `sources/base-system/linux-pam/libpam/pam_item.c`
- **Purpose:** Generic item setter/getter APIs plus `pam_get_user`.
- **Important symbols/config:** `pam_set_item`, `pam_get_item`, `pam_get_user`; enforces module-only access for authtok items, lowercases service names, handles conversation resume state.
- **Dependencies:** `pam_handle_t` internals, conversation callbacks, i18n.
- **Integration role:** Shared state access boundary between app/module and libpam internals.
- **Risks:** Sensitive fields require overwrite on replacement; conversation resume prompt mismatch aborts flow.
- **Study notes:** Setting `PAM_SERVICE` invalidates loaded handlers for reload.

### `sources/base-system/linux-pam/libpam/pam_misc.c`
- **Purpose:** Core utility helpers (tokenization, duplication, argv parsing, sanitization, control parsing).
- **Important symbols/config:** `_pam_tokenize`, `_pam_strdup`, `_pam_memdup`, `_pam_mkargv`, `_pam_sanitize`, `_pam_parse_control`.
- **Dependencies:** token tables from `pam_tokens.h`, syslog, libc string/ctype.
- **Integration role:** Shared plumbing for config parsing and security hygiene.
- **Risks:** Parser behavior directly affects policy interpretation; jump parsing overflow guarded but still critical code.
- **Study notes:** `_pam_tokenize` has special bracket token mode for control expressions.

### `sources/base-system/linux-pam/libpam/pam_modutil_check_user.c`
- **Purpose:** Validate that a username exists in passwd-style file.
- **Important symbols/config:** `pam_modutil_check_user_in_passwd`; default file `/etc/passwd`; rejects `:` in username.
- **Dependencies:** stdio/syslog.
- **Integration role:** Optional hardening helper for modules validating local user presence.
- **Risks:** Uses plain file scan; NSS/non-file user backends are not considered.
- **Study notes:** Continues scanning after match to reduce timing leak on existence checks.

### `sources/base-system/linux-pam/libpam/pam_modutil_cleanup.c`
- **Purpose:** `pam_set_data` cleanup callbacks for common allocated structures.
- **Important symbols/config:** `pam_modutil_cleanup*` variants scrub password fields before free.
- **Dependencies:** passwd/group/shadow struct layouts.
- **Integration role:** Safe deallocation hooks used by modutil caching helpers.
- **Risks:** Only scrubs selected sensitive fields; assumes buffer ownership/layout compatibility.
- **Study notes:** Centralizes cleanup policy to avoid per-module mistakes.

### `sources/base-system/linux-pam/libpam/pam_modutil_getgrgid.c`
- **Purpose:** Reentrant-ish `getgrgid` helper with PAM-lifetime caching.
- **Important symbols/config:** `pam_modutil_getgrgid`; dynamic buffer growth loop; stores result via `pam_set_data`.
- **Dependencies:** `getgrgid_r` when available; fallback `getgrgid`.
- **Integration role:** Shared identity lookup primitive for modules.
- **Risks:** Cache key uses formatted strings and linear probing for uniqueness; potential memory churn under heavy repeated lookups.
- **Study notes:** Similar implementation pattern repeats across get* wrappers.

### `sources/base-system/linux-pam/libpam/pam_modutil_getgrnam.c`
- **Purpose:** Group-name lookup helper mirroring `getgrnam_r` semantics.
- **Important symbols/config:** `pam_modutil_getgrnam`; same growth-and-cache pattern as `getgrgid`.
- **Dependencies:** libc NSS group APIs.
- **Integration role:** Used by group membership helpers and modules needing safe lookups.
- **Risks:** Same caching/loop complexity as sister functions.
- **Study notes:** Returns direct libc pointer only on non-reentrant fallback builds.

### `sources/base-system/linux-pam/libpam/pam_modutil_getlogin.c`
- **Purpose:** Cached wrapper around `getlogin()`.
- **Important symbols/config:** Stores login name under `_pammodutil_getlogin` via `pam_set_data`.
- **Dependencies:** `getlogin`, `strdup`.
- **Integration role:** Shared utility to avoid repeated direct `getlogin` calls.
- **Risks:** `getlogin()` reliability depends on controlling terminal/session state.
- **Study notes:** Cache lifetime is PAM handle lifetime.

### `sources/base-system/linux-pam/libpam/pam_modutil_getpwnam.c`
- **Purpose:** User-name lookup helper (`getpwnam_r` + cache).
- **Important symbols/config:** `pam_modutil_getpwnam`; dynamic buffer expansion and cleanup callback registration.
- **Dependencies:** passwd NSS APIs.
- **Integration role:** Widely used by modules and group-check helpers.
- **Risks:** Fallback non-reentrant `getpwnam` in some builds can be thread-hostile.
- **Study notes:** Registration name includes username and index suffix.

### `sources/base-system/linux-pam/libpam/pam_modutil_getpwuid.c`
- **Purpose:** UID lookup helper (`getpwuid_r` + cache).
- **Important symbols/config:** `pam_modutil_getpwuid`; same structure as `getpwnam`.
- **Dependencies:** passwd NSS APIs.
- **Integration role:** Common uid-to-user resolution path.
- **Risks:** Same as other modutil lookup wrappers (memory growth/fallback behavior).
- **Study notes:** Uses `%ld` cast for uid in cache key naming.

### `sources/base-system/linux-pam/libpam/pam_modutil_getspnam.c`
- **Purpose:** Shadow entry lookup helper (`getspnam_r` + cache).
- **Important symbols/config:** `pam_modutil_getspnam`; cleanup uses shadow scrubbing callback.
- **Dependencies:** shadow APIs (`<shadow.h>`), often privileged environment.
- **Integration role:** Password-related modules needing shadow data.
- **Risks:** Sensitive data handling; fallback `getspnam` is non-reentrant and privileged.
- **Study notes:** Scrubbing callback targets `sp_pwdp` before free.

### `sources/base-system/linux-pam/libpam/pam_modutil_ingroup.c`
- **Purpose:** Group membership utility functions for user/group by name/uid/gid.
- **Important symbols/config:** `pam_modutil_user_in_group_*`; checks primary gid, group member list, optional `getgrouplist`.
- **Dependencies:** modutil passwd/group lookups; libc group APIs.
- **Integration role:** Policy helper for access-control modules.
- **Risks:** Membership semantics depend on NSS backend consistency and `getgrouplist` availability.
- **Study notes:** `checkgrouplist` retries with growing group array up to hard max.

### `sources/base-system/linux-pam/libpam/pam_modutil_ioloop.c`
- **Purpose:** Reliable full read/write loops with EINTR handling.
- **Important symbols/config:** `pam_modutil_read`, `pam_modutil_write`; validates non-negative byte count.
- **Dependencies:** unistd/errno.
- **Integration role:** Utility for modules/helpers doing fd I/O.
- **Risks:** Returns partial count on EOF/zero-write; callers must handle short operations correctly.
- **Study notes:** Straightforward POSIX retry wrapper behavior.

### `sources/base-system/linux-pam/libpam/pam_modutil_priv.c`
- **Purpose:** Temporary privilege dropping/restoration helpers using fsuid/fsgid.
- **Important symbols/config:** `pam_modutil_drop_priv`, `pam_modutil_regain_priv`; state machine via magic constants and saved groups/uids/gids.
- **Dependencies:** fsuid APIs, group APIs, syslog.
- **Integration role:** Lets modules safely execute file operations under target user privileges.
- **Risks:** Credential transition failure paths are complex; must avoid leaving process in inconsistent privilege state.
- **Study notes:** Non-root or target-root paths intentionally become no-op with special state marker.

### `sources/base-system/linux-pam/libpam/pam_modutil_private.h`
- **Purpose:** Private header for modutil internals.
- **Important symbols/config:** Buffer growth constants (`PWD_INITIAL_LENGTH`, shifts/limits), cleanup function declarations.
- **Dependencies:** PAM public headers and config macros.
- **Integration role:** Shared compile-time contract across modutil source files.
- **Risks:** Tuning constants affect memory behavior and retry ceilings.
- **Study notes:** `PWD_LENGTH_SHIFT=4` means 16x growth per retry step.

### `sources/base-system/linux-pam/libpam/pam_modutil_sanitize.c`
- **Purpose:** Sanitize helper process file descriptors before executing helper logic.
- **Important symbols/config:** `pam_modutil_sanitize_helper_fds`; redirects stdio modes (`PIPE`, `NULL`, `IGNORE`) and closes all fds > 2.
- **Dependencies:** `close_range` (optional), rlimit fallback loop, fd/syslog APIs.
- **Integration role:** Hardening helper to reduce fd-leak and unintended I/O channels.
- **Risks:** Misuse can break helpers expecting inherited descriptors; fallback close loop uses bounded heuristic.
- **Study notes:** Optimizes same-mode stdout/stderr by duping stderr to stdout.

### `sources/base-system/linux-pam/libpam/pam_modutil_searchkey.c`
- **Purpose:** Lookup key values in `login.defs`-style config files.
- **Important symbols/config:** `pam_modutil_search_key`; optional econf path for `/etc/login.defs`, fallback manual parser for `key[ =]value`.
- **Dependencies:** stdio/string parsing; optional `pam_econf`.
- **Integration role:** Shared config-reading utility for modules.
- **Risks:** Simple parser may not cover all edge-case syntax variants; case-insensitive key compare.
- **Study notes:** Comment stripping (`#`) and whitespace normalization are built-in.

### `sources/base-system/linux-pam/libpam/pam_password.c`
- **Purpose:** Public password change API `pam_chauthtok`.
- **Important symbols/config:** Enforces app cannot set `PAM_PRELIM_CHECK`/`PAM_UPDATE_AUTHTOK`; two-phase dispatch (prelim then update), timer/sanitize handling, resume support.
- **Dependencies:** dispatcher, delay helpers.
- **Integration role:** Orchestrates password update stacks with proper phase semantics.
- **Risks:** Interrupted (`PAM_INCOMPLETE`) flows must resume correctly or leave `former.update` inconsistent.
- **Study notes:** Mirrors auth timing-hardening pattern for failure paths.

### `sources/base-system/linux-pam/libpam/pam_prelude.c`
- **Purpose:** Optional Prelude IDS alert emission for PAM auth outcomes (`#ifdef PRELUDE`).
- **Important symbols/config:** `prelude_send_alert`, large IDMEF message construction pipeline, analyzer metadata constants.
- **Dependencies:** `libprelude` and IDMEF APIs.
- **Integration role:** Extra security telemetry path called from auth flow when compiled in.
- **Risks:** Heavy external dependency and many failure points; errors are logged and non-fatal.
- **Study notes:** Collects service/user/ruser/rhost/tty from PAM items into source/target metadata.

### `sources/base-system/linux-pam/libpam/pam_prelude.h`
- **Purpose:** Header declaration for Prelude alert function.
- **Important symbols/config:** `void prelude_send_alert(pam_handle_t *, int)`.
- **Dependencies:** PAM type definitions.
- **Integration role:** Interface boundary between auth logic and optional Prelude implementation.
- **Risks:** Build-time mismatch if `PRELUDE` config differs across units.
- **Study notes:** Very small glue header, no additional policy.

### `sources/base-system/linux-pam/libpam/pam_private.h`
- **Purpose:** Core private API and data model for libpam internals.
- **Important symbols/config:** `pam_handle` layout, handler/module structures, action constants, config paths, helper prototypes, caller-context macros (`__PAM_TO_MODULE`/`__PAM_TO_APP`).
- **Dependencies:** config macros, PAM public headers.
- **Integration role:** Defines the internal contract binding nearly all libpam C files.
- **Risks:** Any layout/semantic change is high-impact; security-sensitive fields (tokens, state, callbacks) are centralized here.
- **Study notes:** Dispatcher semantics (`_PAM_ACTION_*`, `PAM_SUBSTACK_MAX_LEVEL`) are encoded here, with token tables externalized.

### `sources/base-system/linux-pam/libpam/pam_session.c`
- **Purpose:** Public session APIs `pam_open_session` and `pam_close_session`.
- **Important symbols/config:** Validates handle/caller context and dispatches to session choices.
- **Dependencies:** dispatcher.
- **Integration role:** Entry points for session start/end module stacks.
- **Risks:** Minimal local logic; behavior tied to config and dispatch semantics.
- **Study notes:** `close_session` later may use cached-chain behavior in dispatcher.

### `sources/base-system/linux-pam/libpam/pam_start.c`
- **Purpose:** Initialize PAM transaction handle (`pam_start`, `pam_start_confdir`).
- **Important symbols/config:** `_pam_start_internal`; validates args, canonicalizes service name, initializes conversation/env/timer/handlers, optionally binds gettext domain.
- **Dependencies:** env/handler init helpers, syslog, i18n.
- **Integration role:** Primary lifecycle entrypoint that prepares all per-transaction state.
- **Risks:** Initialization failure cleanup must stay complete to avoid leaks/partial state.
- **Study notes:** Strips path components from `service_name` to enforce file-below-`pam.d` semantics.

### `sources/base-system/linux-pam/libpam/pam_strerror.c`
- **Purpose:** Map PAM status codes to user-facing localized strings.
- **Important symbols/config:** `pam_strerror` switch over known `PAM_*` values.
- **Dependencies:** i18n macros.
- **Integration role:** Shared error text for apps, modules, and internal logs.
- **Risks:** New status codes require updates or they degrade to “Unknown PAM error.”
- **Study notes:** Includes newer async-related messages (`PAM_CONV_AGAIN`, `PAM_INCOMPLETE`).

### `sources/base-system/linux-pam/libpam/pam_syslog.c`
- **Purpose:** Structured logging helpers for PAM and modules.
- **Important symbols/config:** `pam_vsyslog`, `pam_syslog`, `_pam_choice2str`; prefixes logs with module/service/stack choice context when available.
- **Dependencies:** syslog, varargs, pam handle metadata.
- **Integration role:** Unified logging path used across libpam codebase.
- **Risks:** Formatting allocations (`asprintf`/`vasprintf`) can fail; code handles this with fallback syslog.
- **Study notes:** Preserves caller `errno` around formatting/logging operations.

### `sources/base-system/linux-pam/libpam/pam_tokens.h`
- **Purpose:** Token tables for config parser return-code/action strings.
- **Important symbols/config:** `_pam_token_actions`, `_pam_token_returns` arrays aligned with dispatcher constants and `_PAM_RETURN_VALUES`.
- **Dependencies:** private action/return constant definitions.
- **Integration role:** Shared vocabulary for parsing control fields in PAM config.
- **Risks:** Array/order mismatch with constants would corrupt policy parsing.
- **Study notes:** Includes `"default"` sentinel entry used by control parser.

### `sources/base-system/linux-pam/libpam/pam_vprompt.c`
- **Purpose:** Conversation prompt helpers with `va_list` and variadic wrappers.
- **Important symbols/config:** `pam_vprompt`, `pam_prompt`; resolves `PAM_CONV`, formats message, invokes app conversation callback, sanitizes/free response buffers.
- **Dependencies:** conversation item access, syslog, varargs allocation.
- **Integration role:** Common prompting mechanism used by token/user acquisition helpers.
- **Risks:** Caller must respect ownership/cleanup semantics of returned response string.
- **Study notes:** Logs conversation failures and scrubs temporary formatted prompt memory.

