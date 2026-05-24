# Research: sources/desktop/glib/gio/gdbusauthmechanismexternal.h

Source group: `group-009754-9e7d6dd4ae9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/gdbusactiongroup.h`
- **Purpose:** Public declaration for `GDBusActionGroup`, a `GActionGroup`-style proxy bound to a remote D-Bus object.
- **Important symbols/config:** GObject type macros (`G_TYPE_DBUS_ACTION_GROUP`, casts/checks), `g_dbus_action_group_get_type()`, and factory `g_dbus_action_group_get(connection, bus_name, object_path)`.
- **Dependencies:** `giotypes.h`, GObject type system, and `GDBusConnection`.
- **Integration role:** Entry point for consumers who want remote actions via GIO API without manual D-Bus method wiring.
- **Risks/study notes:** Header-only surface; actual behavior depends on implementation elsewhere (lifetime/caching/threading not visible here).

## `sources/desktop/glib/gio/gdbusaddress.c`
- **Purpose:** Core D-Bus address handling: parse/validate addresses, connect to transports, resolve well-known bus addresses, and provide sync/async stream acquisition.
- **Important symbols/config:**  
  `g_dbus_is_address()`, `g_dbus_is_supported_address()`, `_g_dbus_address_parse_entry()`, `g_dbus_address_get_stream[_sync|_finish]()`, `g_dbus_address_get_for_bus_sync()`, `g_dbus_address_escape_value()`.  
  Transport handling for `unix`, `tcp`, `nonce-tcp`, and `autolaunch:`.
- **Dependencies:** GIO networking (`GSocketClient`, `GNetworkAddress`, `GUnixSocketAddress`), streams/tasks, platform APIs (`stat`, `geteuid`, Win32), GLib private helpers, env vars.
- **Integration role:** Feeds `GDBusConnection` creation by turning D-Bus address strings into connected `GIOStream`s and bus address strings.
- **Risks/study notes:**  
  - `host` validation is TODO in TCP paths.  
  - `is_valid_unix()` accepts `dir`/`tmpdir`, but `g_dbus_address_connect()` only implements `path`/`abstract` for `unix` connect.  
  - Autolaunch relies on platform-specific behavior (`dbus-launch`/X11 on Unix).  
  - Setuid hardening is present (ignores env/spawn paths), important for threat model review.

## `sources/desktop/glib/gio/gdbusaddress.h`
- **Purpose:** Public API declarations for D-Bus address utilities.
- **Important symbols/config:** Decls for escaping, validation, stream connection (sync/async), and bus-type-to-address lookup.
- **Dependencies:** `giotypes.h`; public GIO ABI macros (`GIO_AVAILABLE_IN_*`).
- **Integration role:** Stable include surface used by higher-level connection constructors and applications.
- **Risks/study notes:** API includes both validation-only and connection-performing calls; callers must choose the correct layer (`is_supported_address` vs actual connect).

## `sources/desktop/glib/gio/gdbusauth.c`
- **Purpose:** Implements D-Bus SASL-like authentication handshake for both client and server over a `GIOStream`.
- **Important symbols/config:**  
  `GDBusAuth` object (`stream` property), mechanism registration/sorting, `_g_dbus_auth_run_client()`, `_g_dbus_auth_run_server()`, capability negotiation (`NEGOTIATE_UNIX_FD`), custom safe line readers, `hexdecode()`.
- **Dependencies:** Mechanism subclasses (`ANON`, `EXTERNAL`, `SHA1`), `GCredentials`, Unix credential passing, data streams, `GDBusAuthObserver`.
- **Integration role:** Authentication engine used before full message processing in `GDBusConnection`.
- **Risks/study notes:**  
  - Complex state machines with `goto` paths increase maintenance risk.  
  - Protocol parser is strict; malformed lines fail hard (good for robustness, can reduce interoperability tolerance).  
  - Safe line reader is intentionally unbuffered/slow to avoid over-reading into first D-Bus message.

## `sources/desktop/glib/gio/gdbusauth.h`
- **Purpose:** Private header for internal `GDBusAuth` type and run functions.
- **Important symbols/config:** `_g_dbus_auth_new()`, `_g_dbus_auth_run_server()`, `_g_dbus_auth_run_client()`, GType macros.
- **Dependencies:** Internal GIO compilation only (`#error` if external include).
- **Integration role:** Internal contract between connection setup code and auth engine.
- **Risks/study notes:** Contains TODOs about mechanism selection/config and negotiated feature exposure, indicating known extension gaps.

## `sources/desktop/glib/gio/gdbusauthmechanism.c`
- **Purpose:** Abstract base class plumbing for auth mechanisms, with virtual dispatch helpers for server/client flows.
- **Important symbols/config:**  
  `GDBusAuthMechanism` private fields (`stream`, `credentials`), virtual wrappers (`*_initiate`, `*_data_send`, `*_get_state`, etc.), static metadata accessors (`_get_name`, `_get_priority`).
- **Dependencies:** GObject, `GCredentials`, `GIOStream`.
- **Integration role:** Shared mechanism interface used by `gdbusauth.c` to remain mechanism-agnostic.
- **Risks/study notes:** `g_type_class_ref()` results are not unref’d in metadata helpers; likely intentional for process-lifetime type classes but worth confirming in memory audits.

## `sources/desktop/glib/gio/gdbusauthmechanism.h`
- **Purpose:** Private abstract interface definition for auth mechanisms.
- **Important symbols/config:** `GDBusAuthMechanismState` enum and full vtable contract for server/client methods plus optional data encoding.
- **Dependencies:** Private GIO-only include policy.
- **Integration role:** ABI contract for built-in and potential future mechanisms.
- **Risks/study notes:** Vtable is extensive; implementers must keep state transitions coherent with caller expectations in `gdbusauth.c`.

## `sources/desktop/glib/gio/gdbusauthmechanismanon.c`
- **Purpose:** Implements `ANONYMOUS` auth mechanism.
- **Important symbols/config:** Priority `50`, name `"ANONYMOUS"`, immediate accept behavior, client initial response `"GDBus 0.1"`.
- **Dependencies:** Inherits `GDBusAuthMechanism`.
- **Integration role:** Fallback mechanism when allowed by policy.
- **Risks/study notes:** No identity assurance; should be disabled for security-sensitive servers via `GDBusAuthObserver`/server flags.

## `sources/desktop/glib/gio/gdbusauthmechanismanon.h`
- **Purpose:** Private type declaration/macros for ANONYMOUS mechanism class.
- **Important symbols/config:** GType getter and cast/check macros.
- **Dependencies:** Base mechanism header.
- **Integration role:** Internal registration/instantiation target.
- **Risks/study notes:** Boilerplate only; behavior is entirely in `.c`.

## `sources/desktop/glib/gio/gdbusauthmechanismexternal.c`
- **Purpose:** Implements `EXTERNAL` mechanism using out-of-band credentials (UID/SID).
- **Important symbols/config:** Priority `100`, name `"EXTERNAL"`, credential matching (`data_matches_credentials()`), cross-namespace behavior in client initiate path.
- **Dependencies:** `GCredentials`; Unix user IDs; Win32 SID helpers.
- **Integration role:** Preferred modern mechanism when credential passing is available.
- **Risks/study notes:**  
  - Security depends on trustworthy credential transport and platform implementation.  
  - Non-Unix credential comparison path is largely TODO outside Win32.  
  - Compatibility logic for older GDBus servers introduces conditional protocol behavior.

## `sources/desktop/glib/gio/gdbusauthmechanismexternal.h`
- **Purpose:** Private type declaration/macros for EXTERNAL mechanism.
- **Important symbols/config:** GType getter and cast/check macros.
- **Dependencies:** Base mechanism header.
- **Integration role:** Enables auth engine to instantiate EXTERNAL mechanism class.
- **Risks/study notes:** Boilerplate only.

## `sources/desktop/glib/gio/gdbusauthmechanismsha1.c`
- **Purpose:** Implements legacy `DBUS_COOKIE_SHA1` challenge-response mechanism with on-disk keyring management and lockfile coordination.
- **Important symbols/config:**  
  Priority `0`, name `"DBUS_COOKIE_SHA1"`, keyring constants (`NEW_KEY_TIMEOUT_SECONDS`, `EXPIRE_KEYS_TIMEOUT_SECONDS`, `MAX_TIME_TRAVEL_SECONDS`), lockfile flow (`.lock`), cookie context validation, SHA1 computation path.
- **Dependencies:** File I/O/stat/open/unlink, GLib random/checksum/file helpers, platform UID/SID APIs, setuid checks.
- **Integration role:** Backward-compatible auth mechanism when EXTERNAL is unavailable/disallowed.
- **Risks/study notes:**  
  - Uses SHA-1 and file-based cookies (legacy design; weaker than modern mechanisms).  
  - Keyring/lockfile logic is complex and race-sensitive.  
  - Random generation uses GLib PRNG APIs, not explicitly cryptographic RNG.  
  - Review `changed_file` handling in stale-entry pruning paths for correctness.

## `sources/desktop/glib/gio/gdbusauthmechanismsha1.h`
- **Purpose:** Private type declaration/macros for SHA1 mechanism.
- **Important symbols/config:** GType getter and cast/check macros.
- **Dependencies:** Base mechanism header.
- **Integration role:** Internal registration and creation of cookie-based mechanism.
- **Risks/study notes:** Boilerplate only.

## `sources/desktop/glib/gio/gdbusauthobserver.c`
- **Purpose:** Implements `GDBusAuthObserver`, a public hook object for auth policy decisions.
- **Important symbols/config:** Signals: `authorize-authenticated-peer` and `allow-mechanism`; defaults allow everything.
- **Dependencies:** GObject signal system, `GCredentials`, `GIOStream`, internal marshallers.
- **Integration role:** Policy injection point used by server-side auth to whitelist mechanisms and authorize peers post-authentication.
- **Risks/study notes:** Defaults are permissive; production servers should install explicit handlers or use restrictive server flags.

## `sources/desktop/glib/gio/gdbusauthobserver.h`
- **Purpose:** Public API for creating and invoking `GDBusAuthObserver`.
- **Important symbols/config:** Type macros/getter, constructor, authorization/mechanism-check invocation functions.
- **Dependencies:** Public GIO types and availability macros.
- **Integration role:** Consumer-facing policy API for `GDBusServer`/`GDBusConnection`.
- **Risks/study notes:** API only exposes coarse-grained mechanism name + credentials/stream context; finer policy needs custom logic in handlers.

## `sources/desktop/glib/gio/gdbusconnection.h`
- **Purpose:** Main public API surface for D-Bus connections: creation, lifecycle, messaging, object/subtree export, signal subscription, and filters.
- **Important symbols/config:**  
  Constructors (`g_bus_get*`, `g_dbus_connection_new*`, `*_for_address*`), sync/async close/flush/call/send, export APIs (`register_object`, subtree vtables), signal APIs, filter APIs, capability/flags queries.
- **Dependencies:** Broad GIO/GObject/D-Bus type ecosystem (`GDBusMessage`, `GVariant`, `GUnixFDList`, introspection structs, closures).
- **Integration role:** Central façade consumed by both client and service code after stream/auth setup completes.
- **Risks/study notes:**  
  - Very large API with mixed sync/async paths; misuse can cause deadlocks or main-context/threading bugs.  
  - Object/subtree registration requires strict lifecycle management for registration/filter IDs.  
  - Unix-FD features are platform-conditional; portability paths must account for `#ifdef G_OS_UNIX`.

