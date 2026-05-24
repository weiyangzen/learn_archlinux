# Research: sources/base-system/polkit/src/polkitbackend/polkitbackendsessionmonitor-systemd.c

Source group: `group-004341-af2683806b8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendinteractiveauthority.c`
- **Purpose:** Core interactive authorization engine (`PolkitBackendAuthority` subclass) that evaluates policy, mediates authentication agents, and manages temporary authorizations.
- **Important symbols/configuration:** `PolkitBackendInteractiveAuthorityPrivate`, `check_authorization_sync()`, `polkit_backend_interactive_authority_check_authorization()`, `may_identity_check_authorization()`, `AuthenticationAgent`, `AuthenticationSession`, `TemporaryAuthorizationStore`; temporary auth lifetime hardcoded to `5 * 60` seconds.
- **Dependencies:** GLib/GObject/GIO (`GDBus`, async result, signals, timeouts), libpolkit core types, session monitor, action pool, POSIX account/group/netgroup APIs, locale/gettext APIs.
- **Integration role:** Bridges D-Bus callers -> policy action lookup -> implicit/temporary/implied auth -> optional interactive challenge via registered agent; emits `"changed"` when policies/session/agents/temp-auth state changes.
- **Risks:** Global `setlocale()`/`LANGUAGE` mutation during challenge localization is process-global and thread-sensitive; several O(n) scans over active agents/sessions/temp auths; temporary-auth cleanup uses polling for process disappearance; trust boundary depends on `user_of_subject_matches` race-aware checks.
- **Study notes:** Trace the full authorization path (`check_authorization` -> `check_authorization_sync` -> challenge callback) and the bus-name cleanup path (`NameOwnerChanged` -> cancel sessions/remove agent/remove temp-auth) since those are key lifecycle/security points.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendinteractiveauthority.h`
- **Purpose:** Declares interactive-authority type and subclass extension points.
- **Important symbols/configuration:** Class vfuncs `get_admin_identities` and `check_authorization_sync`; public wrappers `polkit_backend_interactive_authority_get_admin_identities()` and `..._check_authorization_sync()`.
- **Dependencies:** `polkitbackendauthority.h`, backend type declarations, GLib type system.
- **Integration role:** Contract for backends (notably JS authority) to customize admin identity selection and authorization override logic while reusing common interactive flow.
- **Risks:** Marked unstable/private-ish API surface (compile guards warn direct inclusion constraints).
- **Study notes:** Compare these vfuncs with how JS authority implements them to understand policy override injection points.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendjsauthority.cpp`
- **Purpose:** SpiderMonkey-based policy backend implementing JS rule evaluation on top of interactive authority.
- **Important symbols/configuration:** `PolkitBackendJsAuthorityPrivate`; JS globals (`js_global`, `js_polkit`), `load_scripts()`, `polkit_backend_common_reload_scripts()`, runaway-killer (`runaway_killer_*`, `RUNAWAY_KILLER_TIMEOUT`), `subject_to_jsval()`, `action_and_details_to_jsval()`, JS-exposed helpers (`polkit.log`, `polkit.spawn`, `_userIsInNetGroup`); JIT explicitly disabled.
- **Dependencies:** SpiderMonkey JSAPI, GLib/GIO monitors and threading, backend common helpers, passwd/group lookups, optional systemd metadata helpers (pidfd/session/unit/no-new-privileges).
- **Integration role:** Loads `.rules` from configured dirs, compiles/evaluates them, and answers `check_authorization_sync` / admin identity queries via JS functions (`_runRules`, `_runAdminRules` from `init.js`).
- **Risks:** Build-time incompatibility with exact rooting (`#error`); script execution safety depends on interrupt-based timeout/exception model; `polkit.spawn` allows external command execution from rules; some JS property set calls ignore failure returns.
- **Study notes:** Read alongside `initjs.h`/`init.js` and `polkitbackendcommon.*` to map native<->JS contract and reload behavior.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendjsauthority.h`
- **Purpose:** Type declaration for JS authority class.
- **Important symbols/configuration:** `PolkitBackendJsAuthority` extends `PolkitBackendInteractiveAuthority` and carries `priv`; `polkit_backend_js_authority_get_type()`.
- **Dependencies:** Interactive authority header and backend type declarations.
- **Integration role:** Public type anchor used by daemon/backend factory and common JS authority setup code.
- **Risks:** Minimal; mostly ABI/type glue.
- **Study notes:** Behavior is implemented in `.cpp` plus shared “common” helper functions referenced there.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendprivate.h`
- **Purpose:** Compile-time guard for backend-private include scope.
- **Important symbols/configuration:** Only preprocessor include checks; no runtime symbols.
- **Dependencies:** None beyond compile environment.
- **Integration role:** Reserved private header slot for internal declarations.
- **Risks:** None functionally; easy to overlook because currently empty.
- **Study notes:** Treat as scaffolding for internal API hygiene, not behavior.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendsessionmonitor-systemd.c`
- **Purpose:** Systemd/logind-backed implementation of session monitoring and subject->user/session mapping.
- **Important symbols/configuration:** Custom `SdSource`/`sd_source_new()` around `sd_login_monitor`; `polkit_backend_session_monitor_get_user_for_subject()`, `..._get_session_for_subject()`, `..._is_session_local()`, `..._is_session_active()`.
- **Dependencies:** `systemd/sd-login.h`, GLib main loop/source APIs, polkit subjects/identities.
- **Integration role:** Feeds interactive authority with user identity, session locality/activeness, and changed events on login state changes.
- **Risks:** `get_sessions()` is TODO (returns `NULL`); process UID matching is intentionally racy/documented; fallback activity logic can misrepresent multi-session users.
- **Study notes:** Session resolution order is important: pidfd -> pid session -> owner UID display session fallbacks.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendsessionmonitor.c`
- **Purpose:** Legacy ConsoleKit-based session monitor alternative.
- **Important symbols/configuration:** `CKDB_PATH` (`/var/run/ConsoleKit/database`), keyfile cache (`ensure_database/reload_database`), CK D-Bus calls (`GetSessionForUnixProcess`), `get_boolean()` for `is_local`/`is_active`.
- **Dependencies:** GLib key file/file monitor, system D-Bus, ConsoleKit service/schema.
- **Integration role:** Same monitor interface as systemd variant for non-systemd/older deployments.
- **Risks:** `get_sessions()` TODO; tight dependency on ConsoleKit DB/service availability; file mtime cache and DBus/service assumptions can fail in mixed environments.
- **Study notes:** Compare with systemd version to understand compile-time backend selection and divergent trust/runtime behavior.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendsessionmonitor.h`
- **Purpose:** Private interface for session monitor abstraction.
- **Important symbols/configuration:** Constructor, getters (`get_user_for_subject`, `get_session_for_subject`, session local/active predicates), `"changed"` signal type macros.
- **Dependencies:** GLib object system and backend type declarations.
- **Integration role:** Stable internal contract consumed heavily by interactive authority for caller/subject validation and policy context.
- **Risks:** Private header guard prevents external use; ABI expectations are internal.
- **Study notes:** Key semantic point is `result_matches` in `get_user_for_subject`, used for race-aware trust decisions upstream.

### `sources/base-system/polkit/src/polkitbackend/polkitbackendtypes.h`
- **Purpose:** Forward declarations for backend object types.
- **Important symbols/configuration:** Typedefs for `PolkitBackendAuthority`, `PolkitBackendInteractiveAuthority`, `PolkitBackendJsAuthority`, and dummy `PolkitBackendActionLookup`.
- **Dependencies:** GLib base types.
- **Integration role:** Reduces include coupling across backend headers.
- **Risks:** None; purely compile-time structure.
- **Study notes:** Useful for understanding object graph without pulling full class definitions.

### `sources/base-system/polkit/src/polkitbackend/polkitd.c`
- **Purpose:** `polkitd` daemon entrypoint; initializes authority and exports it on system bus.
- **Important symbols/configuration:** CLI options `--replace`, `--no-debug`; `become_user(POLKITD_USER)` privilege drop; bus name `org.freedesktop.PolicyKit1`; object path `/org/freedesktop/PolicyKit1/Authority`; `GIO_USE_VFS=local`.
- **Dependencies:** GLib main loop/options/unix signal helpers, libpolkit backend API, POSIX uid/gid/group primitives, system D-Bus.
- **Integration role:** Process lifecycle orchestration around a backend authority instance (`polkit_backend_authority_get()`, register/unregister, signal handling).
- **Risks:** Hard failure path uses `goto out` patterns (fine but central); `--no-debug` redirects stdio to `/dev/null` which can hide diagnostics; daemon health tied to bus-name ownership loss.
- **Study notes:** Control flow is simple: parse opts -> drop privileges -> own bus name -> register authority -> run main loop -> clean shutdown.

### `sources/base-system/polkit/src/polkitbackend/toarray.pl`
- **Purpose:** Build helper converting a text file into a C string literal array definition.
- **Important symbols/configuration:** Inputs: source filename and array name; escapes backslashes/quotes, appends `\n` per line, prints `static const char <name>[] = ...;`.
- **Dependencies:** Perl runtime only.
- **Integration role:** Likely used to generate embedded JS source blobs (e.g., `initjs.h` from `init.js`).
- **Risks:** No robust argument/error validation beyond file open; line-by-line transformation assumes text input.
- **Study notes:** Tiny utility but important for reproducible embedding of script resources into compiled backend code.

