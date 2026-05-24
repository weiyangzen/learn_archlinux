# Research: sources/desktop/glib/gio/gthreadedresolver-private.h

Source group: `group-009778-d6f808db0d17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/gtestdbus.c`
- **Purpose:** Implements `GTestDBus`, a test helper that launches a private `dbus-daemon`, sets test env vars, and tears it down safely to isolate unit tests from the user session bus.
- **Important symbols/config:** `GTestDBusPrivate` (`flags`, `service_dirs`, `bus_pid`, `bus_address`, `up`, `config_path`), `g_test_dbus_up/down/stop/unset`, `write_config_file()`, `start_daemon()/stop_daemon()`, `_g_object_unref_and_wait_weak_notify()`.
- **Dependencies:** GLib/GObject main loop + weak refs, process spawning (`g_spawn_async_with_pipes_and_fds`), UNIX/Win32 process cleanup paths, internal bus singleton helpers (`_g_bus_get_singleton_if_exists`, `_g_bus_forget_singleton`).
- **Integration role:** Used by GIO tests/fixtures to boot a private bus, inject service directories, and ensure leaked session-bus singletons don’t contaminate subsequent tests.
- **Risks:** Explicitly mutates process environment (`setenv`/`unsetenv`) and is not thread-safe; generated D-Bus policy allows broad send/own/eavesdrop (fine for tests, unsafe elsewhere); crash-cleanup watcher is platform-conditional and complex; relies on external `dbus-daemon`.
- **Study notes:** `g_test_dbus_down()` is stricter than `stop()`: it also waits for session bus singleton destruction to reduce cross-test leakage.

### `sources/desktop/glib/gio/gtestdbus.h`
- **Purpose:** Public API surface for `GTestDBus`.
- **Important symbols/config:** Type macros, `g_test_dbus_new()`, `get_flags()`, `get_bus_address()`, `add_service_dir()`, lifecycle methods (`up/stop/down/unset`), availability tags (`2.34+`).
- **Dependencies:** `gio/giotypes.h`, GObject type system.
- **Integration role:** Header consumed by test code via `<gio/gio.h>`.
- **Risks:** Misuse ordering (adding service dir after `up`) is prevented by runtime checks in `.c`; no extra compile-time enforcement.
- **Study notes:** `stop()` and `down()` have different semantics; tests should usually end with `down()`.

### `sources/desktop/glib/gio/gthemedicon.c`
- **Purpose:** `GThemedIcon` implementation of `GIcon`, maintaining prioritized icon name/fallback/variant lists for themed icon resolution.
- **Important symbols/config:** `init_names`, computed `names`, `use_default_fallbacks`; core algorithm in `g_themed_icon_update_names()`; constructors (`new`, `new_from_names`, `new_with_default_fallbacks`); mutators (`append_name`, `prepend_name`); `GIconIface` hooks (`hash`, `equal`, token serialize/deserialize).
- **Dependencies:** GObject properties, GLib containers (`GList`, `strv`), `GVariant` for serialization.
- **Integration role:** Supplies normalized icon-name candidate list to icon-theme lookup layers (e.g., GTK icon theme resolution).
- **Risks:** Fallback and symbolic-variant generation is order-sensitive and nontrivial; repeated list searches are O(n²)-ish for large name sets (usually small in practice); API callers must understand mutators invalidate prior icon hash expectations.
- **Study notes:** Final `names` includes requested icons first, optional dash-shortened fallbacks, then opposite-style variants (`-symbolic` vs regular), deduplicated.

### `sources/desktop/glib/gio/gthemedicon.h`
- **Purpose:** Public declaration of `GThemedIcon`.
- **Important symbols/config:** Type macros and APIs for construction/mutation/name retrieval.
- **Dependencies:** `gio/giotypes.h`, `GIcon` ecosystem.
- **Integration role:** Stable API entry point for applications/toolkits generating themed icon references.
- **Risks:** Returns internal name array (`transfer none`); callers must not modify/free it.
- **Study notes:** `g_themed_icon_get_names()` exposes computed list, not only user-provided raw names.

### `sources/desktop/glib/gio/gthreadedresolver-private.h`
- **Purpose:** Private test/internal resolver API declarations (Unix only).
- **Important symbols/config:** `g_resolver_records_from_res_query()`, `g_resolver_record_type_to_rrtype()`.
- **Dependencies:** `GResolverRecordType`, DNS parsing internals.
- **Integration role:** Shared between threaded resolver implementation and private tests.
- **Risks:** Private header; not for external ABI expectations.
- **Study notes:** Guard comments indicate intentional private exposure.

### `sources/desktop/glib/gio/gthreadedresolver.c`
- **Purpose:** Implements `GThreadedResolver`, a `GResolver` backend running blocking libc DNS calls in its own thread pool with async/sync wrappers, timeout, and cancellation.
- **Important symbols/config:** `GThreadedResolver.thread_pool` (max 20), `LookupData` state machine (`NOT_YET/COMPLETED/TIMED_OUT/CANCELLED`), `run_task_in_thread_pool_*()`, `threaded_resolver_worker_cb()`, lookup methods for name/address/records, DNS RR parsing helpers (SRV/MX/SOA/NS/TXT).
- **Dependencies:** libc resolver APIs (`getaddrinfo`, `getnameinfo`, `res_query`/`res_nquery`, `DnsQuery_UTF8`), GLib threading/tasks/sources, network monitor caching, platform DNS structs/macros.
- **Integration role:** Default asynchronous name/address/DNS record resolution path in GIO, avoiding blocking main loops and avoiding overloading generic `GTask` pools.
- **Risks:** Complex concurrency between worker completion vs timeout/cancel callbacks; DNS packet parsing robustness is critical (many malformed-packet checks included); behavior differs by platform resolver stack and headers; loopback-interface heuristic may affect address filtering.
- **Study notes:** Uses worker-context sources for timeout/cancel rather than interrupting libc calls; cancellation generally races completion and picks first claimant via CAS.

### `sources/desktop/glib/gio/gthreadedresolver.h`
- **Purpose:** Public type declaration for `GThreadedResolver` final class.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(...)`.
- **Dependencies:** `GResolver` base API.
- **Integration role:** Allows selecting/instantiating threaded resolver implementation where needed.
- **Risks:** Minimal; implementation details hidden.
- **Study notes:** Class exists mostly as concrete resolver backend, not as rich standalone API.

### `sources/desktop/glib/gio/gthreadedsocketservice.c`
- **Purpose:** Implements `GThreadedSocketService`, a `GSocketService` subclass dispatching incoming connections to a thread pool and emitting `::run` in worker threads.
- **Important symbols/config:** Private fields `thread_pool`, `max_threads`, `job_count`; backpressure logic in `incoming()` (`stop` accept when pool saturated, `start` again on completion); `run` signal.
- **Dependencies:** `GSocketService`, `GThreadPool`, GObject signals, internal marshallers.
- **Integration role:** Simple concurrent server abstraction for blocking per-connection handlers.
- **Risks:** Uses global lock macro for `job_count`; handlers run in worker threads so user code must be thread-safe; `max_threads=-1` (no limit) can overcommit resources.
- **Study notes:** Signal return uses `true_handled` accumulator to short-circuit additional handlers.

### `sources/desktop/glib/gio/gthreadedsocketservice.h`
- **Purpose:** Public API/type definitions for `GThreadedSocketService`.
- **Important symbols/config:** Type macros, class vfunc `run`, constructor `g_threaded_socket_service_new(max_threads)`.
- **Dependencies:** `GSocketService` inheritance.
- **Integration role:** API for threaded socket servers.
- **Risks:** Old-style macro-based type declarations (not `G_DECLARE_*`) but standard for legacy ABI.
- **Study notes:** `run` vfunc mirrors signal contract (blocking I/O allowed).

### `sources/desktop/glib/gio/gtlsbackend.c`
- **Purpose:** Implements `GTlsBackend` interface utilities and default backend/database singleton management.
- **Important symbols/config:** `g_tls_backend_get_default()` via extension point `gio-tls-backend`; `default_database` global with lock; type-query helpers for cert/client/server/DTLS/file DB.
- **Dependencies:** GIO module loader internals (`_g_io_module_get_default`), dummy backend fallback, GTlsDatabase.
- **Integration role:** Central dispatch layer selecting active TLS provider (GnuTLS/OpenSSL/other module) and exposing provider types.
- **Risks:** Global singleton/database state is process-wide; replacing default DB affects subsequent connection behavior globally.
- **Study notes:** Supports optional interface methods for backward compatibility (NULL vfuncs tolerated).

### `sources/desktop/glib/gio/gtlsbackend.h`
- **Purpose:** Public `GTlsBackend` interface declaration and extension-point constant.
- **Important symbols/config:** `G_TLS_BACKEND_EXTENSION_POINT_NAME`, vfunc table (`supports_tls`, `supports_dtls`, type getters, default DB getter), accessor APIs.
- **Dependencies:** GType interface machinery.
- **Integration role:** Contract TLS backend modules implement.
- **Risks:** Backend implementors must keep vfunc coverage coherent; partial implementation yields feature gaps.
- **Study notes:** API documents DTLS and file database as capability-dependent.

### `sources/desktop/glib/gio/gtlscertificate.c`
- **Purpose:** Core `GTlsCertificate` abstract API and factory logic for loading certs/keys from PEM, PKCS#12, files, and PKCS#11 URIs; includes chain construction helpers.
- **Important symbols/config:** Extensive properties (`certificate*`, `private-key*`, `issuer`, `pkcs11-uri*`, validity/subject/SAN metadata, `pkcs12-data/password`); parsing helpers `parse_private_key()`, `parse_next_pem_certificate()`, `parse_and_create_certificate*()`.
- **Dependencies:** Default TLS backend certificate type via `g_tls_backend_get_default()`, `GInitable`, file I/O, certificate verification (`g_tls_certificate_verify`) for chain sanity check.
- **Integration role:** Unified high-level certificate loading/parsing API independent of backend-specific concrete certificate class.
- **Risks:** PEM parsing is string-based and format-fragile by design; encrypted PKCS#8 PEM unsupported here; PKCS#12 support depends on backend overriding new properties (otherwise `NOT_SUPPORTED`); issuer-chain built from file order can fail and gracefully degrade.
- **Study notes:** On chain parse failure, code falls back to returning first cert; multiple constructors intentionally preserve compatibility with older backends.

### `sources/desktop/glib/gio/gtlscertificate.h`
- **Purpose:** Public `GTlsCertificate` class/API declarations.
- **Important symbols/config:** Constructors from PEM/file/files/PKCS#12/PKCS#11; verification/comparison/getters for issuer, validity, subject, SAN entries.
- **Dependencies:** TLS enums/types, `GSocketConnectable`, arrays/lists.
- **Integration role:** Primary API apps use for certificate objects in TLS connections.
- **Risks:** Some getters may return `NULL` depending on backend support/data availability; verification flags must not be selectively ignored for security decisions.
- **Study notes:** Versioned additions (`2.68`, `2.70`, `2.72`) indicate evolving metadata and import formats.

### `sources/desktop/glib/gio/gtlsclientconnection.c`
- **Purpose:** Defines `GTlsClientConnection` interface properties and convenience wrappers for client TLS connection behavior.
- **Important symbols/config:** Properties `validation-flags` (deprecated), `server-identity`, `use-ssl3` (deprecated/no-op), `accepted-cas`; constructor `g_tls_client_connection_new()`; session copy API `copy_session_state`.
- **Dependencies:** Default TLS backend client-connection type, `GSocketConnectable`, `GTlsCertificateFlags`.
- **Integration role:** Client-side policy/configuration surface above generic `GTlsConnection`.
- **Risks:** Deprecated validation-flags API is explicitly unsafe to use for selective error ignoring; SSL3 toggles are legacy compatibility no-ops; transfer semantics in getters (unref after `g_object_get`) can be subtle.
- **Study notes:** ALPN/cipher/protocol controls live on `GTlsConnection`; this interface focuses on client identity and validation policy.

### `sources/desktop/glib/gio/gtlsclientconnection.h`
- **Purpose:** Public `GTlsClientConnection` interface declaration.
- **Important symbols/config:** Interface vfunc `copy_session_state`; constructor and getters/setters; deprecation annotations for insecure/obsolete APIs.
- **Dependencies:** `GTlsConnection` interface.
- **Integration role:** Compile-time contract for TLS client implementations and consumers.
- **Risks:** Deprecated calls remain callable, so callers must heed docs rather than rely on compiler warnings alone.
- **Study notes:** `copy_session_state` is optional backend behavior; success is not guaranteed.

### `sources/desktop/glib/gio/gtlsconnection.c`
- **Purpose:** Implements abstract `GTlsConnection` base class API: properties, handshake APIs, certificate/db/interaction controls, ALPN/channel binding/protocol/ciphersuite access, and `accept-certificate` signal plumbing.
- **Important symbols/config:** Properties (`base-io-stream`, `database`, `interaction`, `certificate`, `peer-certificate*`, ALPN fields, protocol/ciphersuite, legacy flags), signal `accept-certificate`, wrappers around subclass vfuncs (`handshake*`, `get_binding_data`, `get_negotiated_protocol`).
- **Dependencies:** `GIOStream` base, TLS backend/database/cert types, async framework (`GAsyncResult`), marshallers.
- **Integration role:** Shared TLS abstraction for both client and server implementations; central API docs encode important security semantics.
- **Risks:** Non-default `GTlsDatabase` has subtle security implications (verification may lose TLS session context); misuse of `accept-certificate` to bypass errors is dangerous; `base-io-stream` concurrency restrictions are strict.
- **Study notes:** Legacy rehandshake and system-certdb APIs are kept for compatibility but behavior is constrained/deprecated.

### `sources/desktop/glib/gio/gtlsconnection.h`
- **Purpose:** Public class declaration for `GTlsConnection` and related API.
- **Important symbols/config:** Class vfuncs (`handshake`, async variants, `get_binding_data`, `get_negotiated_protocol`), property-related setters/getters, error quarks `G_TLS_ERROR` and `G_TLS_CHANNEL_BINDING_ERROR`.
- **Dependencies:** `GIOStream`, TLS-related types.
- **Integration role:** Main public contract for TLS-capable I/O streams.
- **Risks:** Exposes both modern and deprecated APIs; consumers need to choose newer interfaces (`database`, ALPN, protocol introspection).
- **Study notes:** Includes protected helper `g_tls_connection_emit_accept_certificate()` for backend implementors.

