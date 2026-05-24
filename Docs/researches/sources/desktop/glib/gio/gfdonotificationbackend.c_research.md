# Research: sources/desktop/glib/gio/gfdonotificationbackend.c

Source group: `group-009760-897b1d2626f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/gio/gdtlsconnection.c`
- **Purpose:** Defines `GDtlsConnection` interface defaults and public wrapper API for DTLS over `GDatagramBased` (properties, signal, sync/async handshake/shutdown/close, ALPN, channel binding, protocol/ciphersuite info).
- **Important symbols/config:** `G_DEFINE_INTERFACE (GDtlsConnection, ...)`; interface properties like `base-socket`, `database`, `interaction`, `require-close-notify`, `certificate`, `peer-certificate*`, `advertised-protocols`, `negotiated-protocol`, `protocol-version`, `ciphersuite-name`; signal `accept-certificate` with `g_signal_accumulator_true_handled`.
- **Dependencies:** Core GObject/GIO (`GDatagramBased`, `GCancellable`, async result types), TLS types (`GTlsCertificate`, `GTlsDatabase`, `GTlsInteraction`, `GTlsProtocolVersion`, channel-binding error domain), backend-provided virtuals via `GDtlsConnectionInterface`.
- **Integration role:** Central API surface used by DTLS client/server implementations; wrappers delegate to backend virtual methods and normalize behavior/doc guarantees.
- **Risks:** Security-sensitive knobs (`database`, `require-close-notify`, certificate acceptance) can weaken validation if misused; `rehandshake-mode` is deprecated and effectively forced; backend optional virtuals can return `NULL`/not-implemented paths.
- **Study notes:** `g_dtls_connection_shutdown_async()` currently passes `TRUE, TRUE` to `iface->shutdown_async` regardless of caller flags, which conflicts with docs and is worth verifying in upstream history/tests.

### FILE: `sources/desktop/glib/gio/gdtlsconnection.h`
- **Purpose:** Public interface declaration for `GDtlsConnection`.
- **Important symbols/config:** `GDtlsConnectionInterface` vtable (`handshake*`, `shutdown*`, ALPN methods, `get_binding_data`); API prototypes for setters/getters and lifecycle; availability/deprecation macros (`GIO_AVAILABLE_IN_*`, `GIO_DEPRECATED_IN_*`).
- **Dependencies:** `gio/gdatagrambased.h`, TLS-related opaque types, GObject type system macros.
- **Integration role:** Contract between front-end API wrappers and backend DTLS implementations.
- **Risks:** Interface implementers must provide mandatory virtuals consistently with documented semantics; deprecated APIs remain exposed for ABI compatibility.
- **Study notes:** Header clearly separates protected helper (`g_dtls_connection_emit_accept_certificate`) from regular public API.

### FILE: `sources/desktop/glib/gio/gdtlsserverconnection.c`
- **Purpose:** Defines `GDtlsServerConnection` interface and constructor helper.
- **Important symbols/config:** `G_DEFINE_INTERFACE (GDtlsServerConnection, ...)`; property `authentication-mode`; constructor `g_dtls_server_connection_new()`.
- **Dependencies:** `GTlsBackend` and `GInitable` for backend-selected concrete type construction.
- **Integration role:** Thin adapter that selects current TLS backend’s DTLS server connection implementation and initializes it with `base-socket` and `certificate`.
- **Risks:** Actual behavior/security depends entirely on backend implementation; if backend unavailable, constructor can fail.
- **Study notes:** Returns `GDatagramBased*` typed as DTLS server connection object, matching DTLS-as-datagram model.

### FILE: `sources/desktop/glib/gio/gdtlsserverconnection.h`
- **Purpose:** Public declaration of server-side DTLS interface and constructor.
- **Important symbols/config:** Type macros, empty interface vtable shell, `g_dtls_server_connection_new()`.
- **Dependencies:** Extends `GDtlsConnection` API surface.
- **Integration role:** Public entry point for creating server DTLS connection wrappers around datagram transports.
- **Risks:** Minimal by itself; semantics delegated to backend object chosen at runtime.
- **Study notes:** Keeps ABI stable while allowing backend-specific concrete classes.

### FILE: `sources/desktop/glib/gio/gdummyfile.c`
- **Purpose:** Implements internal `GDummyFile`, a non-native `GFile` for generic URI handling when no specialized backend exists.
- **Important symbols/config:** `GDummyFile` stores `text_uri` + parsed `GDecodedUri`; implements core `GFileIface` methods (`dup/hash/equal/parent/relative-path/resolve` etc.); URI helpers `_g_decode_uri()`, `_g_encode_uri()`, `unescape_string()`, `g_string_append_encoded()`.
- **Dependencies:** `GFile` interface contracts, GLib path/string utilities, RFC3986-like parsing logic.
- **Integration role:** Fallback URI-based file identity/path logic used by GIO internals for unsupported schemes.
- **Risks:** Custom URI parser is partial (e.g., simplistic host/port handling, no IPv6 bracket parsing shown); fallback path comparisons are string-based and may have edge-case canonicalization mismatches.
- **Study notes:** Marks `supports_thread_contexts = TRUE`; `is_native()` always `FALSE`; relative-path logic requires same URI authority metadata to avoid cross-origin path comparisons.

### FILE: `sources/desktop/glib/gio/gdummyfile.h`
- **Purpose:** Internal header for `GDummyFile` type and constructor.
- **Important symbols/config:** `_g_dummy_file_get_type()`, `_g_dummy_file_new(const char *uri)`.
- **Dependencies:** Includes full `gio/gio.h` (internal usage).
- **Integration role:** Allows other GIO internals to construct dummy file objects.
- **Risks:** Internal API (underscore-prefixed); not for external stability guarantees.
- **Study notes:** Purely minimal type exposure.

### FILE: `sources/desktop/glib/gio/gdummyproxyresolver.c`
- **Purpose:** Provides fallback `GProxyResolver` implementation that always resolves to direct connection.
- **Important symbols/config:** Registers `"dummy"` extension on `G_PROXY_RESOLVER_EXTENSION_POINT_NAME` with low priority `-100`; `lookup()` returns `["direct://"]`; async via `GTask`.
- **Dependencies:** `GProxyResolver`, `GCancellable`, `GTask`, GIO module extension machinery.
- **Integration role:** Ensures proxy resolution API remains functional even when no platform resolver exists.
- **Risks:** Ignores URI and environment/network proxy config; can bypass expected enterprise proxy behavior.
- **Study notes:** `is_supported()` returns `TRUE` unconditionally, reinforcing fallback behavior.

### FILE: `sources/desktop/glib/gio/gdummyproxyresolver.h`
- **Purpose:** Internal type declaration for dummy proxy resolver module object.
- **Important symbols/config:** `_g_dummy_proxy_resolver_get_type()`, type macros.
- **Dependencies:** GIO type system.
- **Integration role:** Supports module registration/instantiation.
- **Risks:** None significant; thin declaration layer.
- **Study notes:** Guarded for internal GIO include policy.

### FILE: `sources/desktop/glib/gio/gdummytlsbackend.c`
- **Purpose:** Implements fallback TLS backend when real TLS/DTLS support is unavailable.
- **Important symbols/config:** `GDummyTlsBackend` implements `GTlsBackend`; registers `"dummy"` extension priority `-100`; dummy types: certificate, TLS connection (client+server), DTLS connection (client+server), TLS database. `GInitable::init` for these returns `G_TLS_ERROR_UNAVAILABLE`.
- **Dependencies:** TLS/DTLS interfaces, `GInitable`, GIO module extension points, i18n error strings.
- **Integration role:** Provides consistent failure-mode objects so API calls fail predictably instead of missing symbols/types.
- **Risks:** Easy to hit runtime “TLS support is not available” if deployment lacks real backend; many properties are overridden but inert.
- **Study notes:** `get_default_database()` lazily creates dummy DB with `g_once_init_enter_pointer`; TLS connection overrides `close_fn` to avoid cascading close on non-existent streams during failed init.

### FILE: `sources/desktop/glib/gio/gdummytlsbackend.h`
- **Purpose:** Internal declaration for dummy TLS backend module object.
- **Important symbols/config:** `_g_dummy_tls_backend_get_type()` + macros.
- **Dependencies:** GIO types/GObject.
- **Integration role:** Enables module object creation and backend extension registration.
- **Risks:** None beyond backend being fallback-only.
- **Study notes:** Minimal header, no API beyond type exposure.

### FILE: `sources/desktop/glib/gio/gemblem.c`
- **Purpose:** Implements `GEmblem`, a `GIcon` wrapper with emblem origin metadata.
- **Important symbols/config:** Properties `icon` (construct-only) and `origin`; constructors `g_emblem_new*`; `GIconIface` methods (`hash/equal/to_tokens/from_tokens/serialize`).
- **Dependencies:** `GIcon` serialization/token APIs, `GVariant`, enum metadata (`GEmblemOrigin`), GIO error domain.
- **Integration role:** Building block for emblemed icons and icon metadata transport across process/storage boundaries.
- **Risks:** Token decode strictly validates version/token count/origin values; malformed strings fail with `G_IO_ERROR_INVALID_ARGUMENT`.
- **Study notes:** Serialization emits structured variant tagged `"emblem"` and stores origin by enum nick.

### FILE: `sources/desktop/glib/gio/gemblem.h`
- **Purpose:** Public API for `GEmblem`.
- **Important symbols/config:** Type macros; constructors and getters.
- **Dependencies:** `gio/gioenums.h` for `GEmblemOrigin`.
- **Integration role:** External-facing API for creating emblem objects attached to icons.
- **Risks:** Callers must pass non-`GEmblem` `GIcon` to constructors (guarded at runtime).
- **Study notes:** Stable API (`GIO_AVAILABLE_IN_ALL`).

### FILE: `sources/desktop/glib/gio/gemblemedicon.c`
- **Purpose:** Implements `GEmblemedIcon`, an icon plus an ordered list of `GEmblem`s.
- **Important symbols/config:** Private struct with base `icon` + `GList *emblems`; property `gicon`; operations `add_emblem`, `clear_emblems`, getters; `GIconIface` hash/equal/tokenize/deserialize/serialize.
- **Dependencies:** `GIcon`, `GEmblem`, `GVariant`, GIO error handling.
- **Integration role:** Composite icon representation used by higher-level UI/notification/file metadata code.
- **Risks:** Emblem ordering is hash-based (`g_emblem_comp`), not semantic; hash collisions can affect sort determinism. Deserialization expects emblem tokens to decode exactly to `GEmblem`.
- **Study notes:** Variant serialization includes optimization to reduce repeated `"emblem"` wrapping for each child emblem.

### FILE: `sources/desktop/glib/gio/gemblemedicon.h`
- **Purpose:** Public API for `GEmblemedIcon`.
- **Important symbols/config:** Type declarations, constructor, emblem list accessors/mutators.
- **Dependencies:** `gicon.h`, `gemblem.h`.
- **Integration role:** Public composite-icon API consumed by apps and GIO internals.
- **Risks:** Returned emblem list is owned by object; external mutation without API is unsafe.
- **Study notes:** Provides explicit `clear_emblems()` since 2.28.

### FILE: `sources/desktop/glib/gio/gfdonotificationbackend.c`
- **Purpose:** Freedesktop.org notification backend (`org.freedesktop.Notifications`) for `GNotificationBackend`.
- **Important symbols/config:** Registers `"freedesktop"` backend; tracks local `FreedesktopNotification` entries (`id`, remote `notify_id`, default action/target); handles `Notify`, `CloseNotification`, and incoming `NotificationClosed`/`ActionInvoked` signals.
- **Dependencies:** D-Bus (`GDBusConnection`), `GApplication`/`GActionGroup`, `GNotification` internals, icon handling (`GFileIcon`, `GThemedIcon`), extension-point system.
- **Integration role:** Runtime bridge from GLib notifications/actions to desktop notification daemon protocol.
- **Risks:** Untrusted action strings over D-Bus are validated, but behavior depends on daemon compliance; warning only printed once on send failure may hide repeated issues; fallback `is_supported()` always true (detection deferred to first send).
- **Study notes:** Converts notification priority to freedesktop urgency byte; rewrites action name `"default"` collision for button actions; cleans in-memory map on bus-name vanish.

### FILE: `sources/desktop/glib/gio/gfile.h`
- **Purpose:** Core public `GFile` interface contract and API declarations for virtual filesystem operations.
- **Important symbols/config:** Massive `GFileIface` vtable (sync/async I/O, metadata, mount ops, copy/move/delete, monitoring, disk usage, thread-context support, `query_exists`); constructors (`new_for_path/uri/...`) and utility APIs.
- **Dependencies:** Broad GIO ecosystem (`GFileInfo`, streams, monitors, mounts, cancellables, async results, operations).
- **Integration role:** Primary abstraction layer for path/URI-backed file operations across local and remote backends.
- **Risks:** Backend implementers must maintain behavioral parity across sync/async paths and error mapping; very large ABI surface increases compatibility burden.
- **Study notes:** Newer additions are version-gated (`move_async` 2.72, closure variants 2.82, iface `query_exists` since 2.84), useful for compatibility audits.

### FILE: `sources/desktop/glib/gio/gfileattribute-priv.h`
- **Purpose:** Private internal attribute-value representation/helpers used by `GFileInfo` machinery.
- **Important symbols/config:** `GFileAttributeValue` struct (bitfield `type`/`status` + union payload), initializer macro `G_FILE_ATTRIBUTE_VALUE_INIT`, set/get/dup/clear utilities and pointer conversion.
- **Dependencies:** Internal coupling to `gfileattribute.h` and `gfileinfo.h`.
- **Integration role:** Internal storage/normalization layer for typed file attributes in GIO metadata operations.
- **Risks:** Private ABI only; incorrect type/status handling can cause union misuse, leaks, or invalid object/string ownership transitions.
- **Study notes:** Provides both typed setters/getters and generic `_set_from_pointer()` path, indicating heavy internal conversion traffic.

