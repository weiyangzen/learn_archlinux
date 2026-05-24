# Research: sources/base-system/sudo/plugins/sudoers/iolog_path_escapes.c

Source group: `group-008324-b624995c3601`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/iolog_path_escapes.c`
- **Purpose:** Defines token expanders for sudo I/O log path templates (`%{seq}`, `%{user}`, `%{group}`, etc.).
- **Important symbols/config:** `fill_seq()` (session id path chunk generation, gated by `SUDOERS_NO_SEQ`), `strlcpy_no_slash()` sanitization, `sudoers_iolog_path_escapes` exported table.
- **Dependencies:** `sudoers_context`, `iolog_nextid()`, group lookup helpers (`sudo_getgrgid`, `sudo_gr_delref`).
- **Integration role:** Consumed by I/O log path formatter to map template escapes to runtime values.
- **Risks:** `fill_seq()` uses static `sessid` (stateful, potential thread-safety concerns if reused concurrently); relies on valid `ctx->runas.pw`.
- **Study notes:** Order matters: `"seq"` must stay first; group fallbacks use numeric `#gid` when name lookup fails.

## `sources/base-system/sudo/plugins/sudoers/ldap.c`
- **Purpose:** Core LDAP sudoers backend: connect/bind, build filters, query roles/defaults, resolve netgroups/non-Unix groups, convert LDAP entries into sudoers parse-tree structures.
- **Important symbols/config:** `sudo_nss_ldap` interface object; `sudo_ldap_open/close/query/getdefs/parse`; two-pass query (`sudo_ldap_build_pass1`, `sudo_ldap_build_pass2`); `ldap_result` aggregation/sort by `sudoOrder`; timed filter via `sudo_ldap_timefilter`; SASL/Kerberos helpers.
- **Dependencies:** LDAP SDK APIs, optional SSL/TLS and SASL APIs, global `ldap_conf` from `ldap_conf.c`, conversion helper `sudo_ldap_role_to_priv()` from `ldap_util.c`, netgroup matcher `sudo_ldap_innetgr_int()`.
- **Integration role:** Implements `sudo_nss` provider so policy evaluation can source privileges/defaults from LDAP instead of local sudoers files.
- **Risks:** Very high complexity and many compile-time branches; memory/error handling paths are dense; static caching (`cached` in `sudo_ldap_getdefs`, per-handle passwd caching) can surprise during long-lived processes; recursion/iteration in netgroup expansion can be expensive.
- **Study notes:** Understand query flow first: config load -> connection options -> bind -> defaults fetch -> pass1/pass2 search -> sort -> LDAP-to-parse-tree conversion.

## `sources/base-system/sudo/plugins/sudoers/ldap_conf.c`
- **Purpose:** Parses LDAP configuration, applies defaults, decodes secrets, validates SASL/KRB settings, and maps config values to LDAP library options.
- **Important symbols/config:** Global `struct ldap_config ldap_conf`; option tables `ldap_conf_global` and `ldap_conf_conn`; `sudo_ldap_read_config()` main parser; `sudo_ldap_set_options_global/conn()`.
- **Dependencies:** sudo config parsing utilities (`sudo_parseln`, `sudo_strtonum`, `sudo_strtobool`), LDAP option APIs, optional TLS/SASL SDK features.
- **Integration role:** Supplies normalized runtime LDAP settings to `ldap.c` before connection and query stages.
- **Risks:** In-place tokenization/mutation of `ldap_conf.host`; many conditional code paths by LDAP vendor/features; secret decoding and file reading paths can fail silently except debug/warn logs.
- **Study notes:** Focus on post-parse normalization steps: SSL mode interpretation, URI-to-host conversion (legacy path), port handling, parenthesizing search filter, secret resolution precedence (`rootbinddn` + ldap.secret vs inline `bindpw`).

## `sources/base-system/sudo/plugins/sudoers/ldap_innetgr.c`
- **Purpose:** LDAP-backed `innetgr` evaluation with nested netgroup traversal.
- **Important symbols/config:** `sudo_ldap_match_netgroup()`, recursive `sudo_ldap_innetgr_base()`, depth/cycle control via `MAX_NETGROUP_DEPTH` and `netgroups_seen`.
- **Dependencies:** LDAP search APIs, `ldap_conf.netgroup_base` / `netgroup_search_filter`, RFC4515 escaping helper `sudo_ldap_value_dup()`.
- **Integration role:** Used by LDAP policy matching when netgroup membership checks are needed.
- **Risks:** Recursive traversal depth capped but still potentially costly on large graphs; malformed triples are treated as non-match; behavior depends on case sensitivity toggle for usernames (`def_case_insensitive_user`).
- **Study notes:** Matching semantics intentionally mirror `innetgr(3)` including wildcard/`-` handling and whitespace trimming.

## `sources/base-system/sudo/plugins/sudoers/ldap_util.c`
- **Purpose:** Shared LDAP utility/conversion layer: parse negation/options, escape filter values, and convert LDAP role attributes into internal `privilege`/`cmndspec` trees.
- **Important symbols/config:** `sudo_ldap_role_to_priv()` central converter; digest parsing (`sudo_ldap_extract_digest[s]`); RFC4515 helpers `sudo_ldap_value_len/cat/dup`; negation helper `sudo_ldap_is_negated()`.
- **Dependencies:** sudoers grammar/member/tag structures (`gram.h`), defaults/tag conversion (`sudoers_defaults_to_tags`, `append_default`), digest constants/utilities.
- **Integration role:** Called by both LDAP backend and SSSD-adjacent paths to avoid duplicate parsing logic.
- **Risks:** Complex inheritance in `sudo_ldap_role_to_priv()` across command specs; partial parse failures can leave many allocated substructures to unwind; subtle precedence rules (negated hosts/commands appended last).
- **Study notes:** Key conceptual model: one LDAP role becomes one privilege containing host list + command specs, with per-role options projected either into tags or defaults.

## `sources/base-system/sudo/plugins/sudoers/linux_audit.c`
- **Purpose:** Linux audit integration for command execution logging.
- **Important symbols/config:** `linux_audit_open()` with cached fd and `AUDIT_NOT_CONFIGURED` sentinel; `linux_audit_command()` flattens argv and calls `audit_log_user_command`.
- **Dependencies:** `libaudit`, conditional `HAVE_LINUX_AUDIT`.
- **Integration role:** Optional audit sink alongside syslog/file/logsrvd paths.
- **Risks:** Command flattening allocates contiguous string; truncation/overflow guarded but still sensitive to very large argv; audit unavailability is intentionally non-fatal.
- **Study notes:** Distinguish “audit unsupported” (returns success-ish path) from real runtime errors.

## `sources/base-system/sudo/plugins/sudoers/linux_audit.h`
- **Purpose:** Minimal public interface for Linux audit hook.
- **Important symbols/config:** `int linux_audit_command(char *const argv[], int result);`
- **Dependencies:** None beyond consumer includes.
- **Integration role:** Keeps audit call site decoupled from implementation file and `#ifdef` internals.
- **Risks:** None significant.
- **Study notes:** API surface is intentionally tiny.

## `sources/base-system/sudo/plugins/sudoers/locale.c`
- **Purpose:** Manages locale switching between user-facing locale and sudoers/logging locale.
- **Important symbols/config:** `current_locale`, `sudoers_initlocale()`, `sudoers_setlocale()`, `sudoers_warn_setlocale()`, `sudoers_locale_callback()`.
- **Dependencies:** libc `setlocale`, defaults/logging integration.
- **Integration role:** Ensures policy/log/audit messages can be emitted in stable sudoers locale while user prompts/errors can still use user locale.
- **Risks:** Global mutable locale state is process-wide and non-thread-safe; fallback behavior mutates stored locale strings (`sudoers_locale` may be forced to `"C"`).
- **Study notes:** `sudoers_warn_setlocale()` is a convenient save/restore wrapper used by warning/logging paths.

## `sources/base-system/sudo/plugins/sudoers/log_client.c`
- **Purpose:** Client for remote log server (`sudo_logsrvd`) protocol, including TCP/TLS connect, protobuf message framing, event-driven read/write, and lifecycle/state management.
- **Important symbols/config:** `client_closure` state machine (`RECV_HELLO` -> `SEND_*` -> `SEND_IO` -> `SEND_EXIT`/`CLOSING`); message formatters (`fmt_accept/reject/alert/io/exit/...`); callbacks `server_msg_cb` and `client_msg_cb`; TLS init/verify/handshake helpers.
- **Dependencies:** sudo event subsystem, protobuf-c generated types (`log_server.pb-c.h`), optional OpenSSL/wolfSSL, host certificate validation helper (`validate_hostname`).
- **Integration role:** Backend used by logging layer to stream decisions and I/O events to remote servers.
- **Risks:** High complexity asynchronous/TLS edge cases; mixed sync (hello) and async phases; shared global `client_closure` for intercepted sessions; error handling can terminate command depending on `ignore_log_errors`.
- **Study notes:** Start with lifecycle: `log_server_open()` connects + sync hello; runtime uses queued writes and persistent reads; `log_server_close()` flushes exit and waits for final commit point.

## `sources/base-system/sudo/plugins/sudoers/log_client.h`
- **Purpose:** Public API and core data structures for remote logging client.
- **Important symbols/config:** `struct client_closure`, `enum client_state`, `MESSAGE_SIZE_MAX`, default ports (`30343`/`30344`), function prototypes for message formatting and open/close.
- **Dependencies:** protobuf-c version gate (`>= 1.30`), optional OpenSSL types.
- **Integration role:** Shared contract between `log_client.c` and callers (notably `logging.c`, iolog/audit paths).
- **Risks:** Struct is large and mutable; consumers must respect state-driven API expectations.
- **Study notes:** `client_closure` fields reflect transport, protocol, buffering, and event handles in one object.

## `sources/base-system/sudo/plugins/sudoers/logging.c`
- **Purpose:** Central sudoers logging orchestration: allow/deny/auth failure logging, alert/reject forwarding, parse-error journaling/mailing, eventlog population, and log sink setup.
- **Important symbols/config:** `log_denial`, `log_failure`, `log_auth_failure`, `log_allowed`, `log_exit_status`, `vlog_warning`; remote server helpers under `SUDOERS_LOG_CLIENT`; `sudoers_to_eventlog()` mapper; `init_eventlog_config()`.
- **Dependencies:** defaults (`def_*` policy knobs), locale helpers, eventlog API, optional remote logging client, audit hooks.
- **Integration role:** Main policy-side logging façade called throughout sudoers decision and execution flow.
- **Risks:** Many behavior branches depend on defaults and mode flags; duplicate-notification suppression logic is subtle; global `warned` and parse-error queue are process-global state.
- **Study notes:** Understand ordering: audit first, then policy-locale logs/mail, then user-locale stderr messaging.

## `sources/base-system/sudo/plugins/sudoers/logging.h`
- **Purpose:** Declares logging/locale APIs and logging-related flags/types.
- **Important symbols/config:** `struct log_details`, `SUDOERS_LOCALE_*`, `SLOG_*` flags, major logging function prototypes.
- **Dependencies:** `eventlog` types, optional OpenSSL fields in `log_details`.
- **Integration role:** Shared header used by policy, logging, and remote log client code paths.
- **Risks:** Flag combinations can be easy to misuse without following `vlog_warning` semantics.
- **Study notes:** `log_details` is the config bundle passed into remote logging client setup.

## `sources/base-system/sudo/plugins/sudoers/lookup.c`
- **Purpose:** Core authorization lookup engine over parsed sudoers/NSS sources, including normal command checks and pseudo-command (`-l`, `-v`, `-k`) handling.
- **Important symbols/config:** `sudoers_lookup()` main entry; `sudoers_lookup_pseudo()`; reverse-order match walk in `sudoers_lookup_check()`; `apply_cmndspec()` applies matched per-command policy/tags to runtime defaults/context.
- **Dependencies:** sudoers parse tree and matchers (`userlist_matches`, `hostlist_matches`, `runaslist_matches`, `cmnd_matches`), defaults system, NSS query interface.
- **Integration role:** Decides ALLOW/DENY and materializes effective execution constraints (role/type, cwd/chroot, tags, timeout, logging toggles).
- **Risks:** Mutates many global/default variables and context fields as side effects; precedence depends on traversal order and tag inheritance; pseudo-command path temporarily overrides `def_runchroot`.
- **Study notes:** For debugging auth behavior, trace: NSS source query order -> first/last match semantics -> `apply_cmndspec()` side effects -> returned `validated` flags.

