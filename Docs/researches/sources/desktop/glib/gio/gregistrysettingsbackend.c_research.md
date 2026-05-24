# Research: sources/desktop/glib/gio/gregistrysettingsbackend.c

Source group: `group-009771-ce85e6519e72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/gpropertyaction.c`
- **Purpose:** Implements `GPropertyAction`, a `GAction` implementation that directly reflects/mutates a `GObject` property as action state.
- **Important symbols/config:** `struct _GPropertyAction` (`name`, `object`, `pspec`, `state_type`, `invert_boolean`); `g_property_action_determine_type()` maps property GTypes to `GVariantType`; `g_property_action_activate()` toggles booleans when parameter is `NULL`; `PROP_INVERT_BOOLEAN` adds negated boolean view.
- **Dependencies:** GObject property system (`GParamSpec`, notify signals), `GAction` interface, settings mapping helpers `g_settings_get_mapping()`/`g_settings_set_mapping()`.
- **Integration role:** Bridges UI/action machinery to object state with no duplicate state store; emits `notify::state` when wrapped property changes.
- **Risks:** Unsupported property types log critical and yield `NULL` state type; relies on construct-property order (`object` must exist before `property-name` handling); no support for flags/object/boxed/pointer/variant properties.
- **Study notes:** Key lifecycle points are property validation in `g_property_action_set_property_name()`, signal hookup/disconnect in `dispose`, and type/parameter behavior split for boolean vs non-boolean properties.

### `sources/desktop/glib/gio/gpropertyaction.h`
- **Purpose:** Public declaration for `GPropertyAction`.
- **Important symbols/config:** Type macros (`G_TYPE_PROPERTY_ACTION`, casts/checks); API `g_property_action_new()`.
- **Dependencies:** `<gio/giotypes.h>` and GObject type system.
- **Integration role:** Exposes creation and runtime type checks for consumers via `<gio/gio.h>`.
- **Risks:** No additional API for runtime validation; callers depend on constructor-time checks in `.c`.
- **Study notes:** Minimal surface; behavior is entirely in implementation file.

### `sources/desktop/glib/gio/gproxy.c`
- **Purpose:** Implements `GProxy` interface helpers and dispatchers.
- **Important symbols/config:** `g_proxy_get_default_for_protocol()` loads `gio-proxy` extension and instantiates by protocol name; thin wrappers `g_proxy_connect*()` and `g_proxy_supports_hostname()`.
- **Dependencies:** GIO module/extension-point system (`_g_io_modules_ensure_loaded`, `G_PROXY_EXTENSION_POINT_NAME`).
- **Integration role:** Runtime plugin entry for concrete proxy protocols (socks/http/etc) used by higher-level networking code.
- **Risks:** If no extension for protocol, returns `NULL`; wrappers assume vfuncs are implemented by provider.
- **Study notes:** Core logic is module lookup/instantiation, not protocol behavior.

### `sources/desktop/glib/gio/gproxy.h`
- **Purpose:** Defines `GProxy` interface contract and extension-point constant.
- **Important symbols/config:** `G_PROXY_EXTENSION_POINT_NAME` = `"gio-proxy"`; `GProxyInterface` vfuncs `connect`, `connect_async`, `connect_finish`, `supports_hostname`.
- **Dependencies:** GIO core types (`GIOStream`, `GProxyAddress`, async types).
- **Integration role:** ABI contract for proxy protocol plugins and callers.
- **Risks:** ABI requires implementers to satisfy full async/sync contract correctly.
- **Study notes:** Read with `gproxy.c` and proxy implementations for full behavior.

### `sources/desktop/glib/gio/gproxyaddress.c`
- **Purpose:** Implements `GProxyAddress`, a `GInetSocketAddress` subclass carrying proxy+destination metadata.
- **Important symbols/config:** Private fields: `protocol`, `dest_protocol`, `dest_hostname`, `dest_port`, `username`, `password`, `uri`; constructor `g_proxy_address_new()`; getters for each field.
- **Dependencies:** Inherits socket address hierarchy (`G_TYPE_INET_SOCKET_ADDRESS`), GObject construct-only properties.
- **Integration role:** Value object passed into `GProxy` connect calls so protocol handlers know tunnel target and auth.
- **Risks:** Stores credentials in plain in-memory strings; no validation beyond property typing.
- **Study notes:** `g_proxy_address_new()` does not set `uri`/`destination-protocol`; those require direct `g_object_new()`.

### `sources/desktop/glib/gio/gproxyaddress.h`
- **Purpose:** Public API/type declaration for `GProxyAddress`.
- **Important symbols/config:** Type macros; constructor and getters (including since-2.34 fields `destination-protocol`, `uri`).
- **Dependencies:** `<gio/ginetsocketaddress.h>`.
- **Integration role:** Shared data model between proxy resolver/enumerator and proxy connector implementations.
- **Risks:** Exposes password getter directly; consumers must treat as sensitive.
- **Study notes:** Struct is public-ish with private pointer; mutation is constructor/property-time only.

### `sources/desktop/glib/gio/gproxyaddressenumerator.c`
- **Purpose:** Wraps destination address enumeration with proxy resolution, yielding `GProxyAddress` results.
- **Important symbols/config:** Private state machine over proxies (`proxies`, `next_proxy`, `addr_enum`, `proxy_address`); sync `next` and async `next_async` flows; `ever_enumerated` enforces `GSocketAddressEnumerator` error contract; `supports_hostname` triggers destination DNS pre-resolution.
- **Dependencies:** `GProxyResolver`, `GProxy`, `GResolver`, `GTask`, `GNetworkAddress`, `GSocketConnectable`.
- **Integration role:** Core connector pipeline stage: turns `dest_uri` + proxy policy into concrete connect attempts.
- **Risks:** Complex state transitions (sync+async parity) are bug-prone; partial errors retained/suppressed after first result by API contract; invalid proxy URIs only warn and skip.
- **Study notes:** Focus on `next_enumerator()`, `g_proxy_address_enumerator_next()`, and async callback chain (`proxy_lookup_cb` → `address_enumerate_cb` → `dest_hostname_lookup_cb`).

### `sources/desktop/glib/gio/gproxyaddressenumerator.h`
- **Purpose:** Type declaration for `GProxyAddressEnumerator`.
- **Important symbols/config:** Subclass of `GSocketAddressEnumerator`; private struct pointer; reserved class slots for ABI.
- **Dependencies:** `<gio/gsocketaddressenumerator.h>`.
- **Integration role:** Internal/public type anchor for proxy-aware enumeration returned by connectables.
- **Risks:** No direct public methods besides type; behavior must be inferred from property-based construction elsewhere.
- **Study notes:** Mostly ABI scaffolding.

### `sources/desktop/glib/gio/gproxyresolver.c`
- **Purpose:** Defines `GProxyResolver` interface API, validation, async wrappers, and default singleton selection.
- **Important symbols/config:** `g_proxy_resolver_get_default()` via `_g_io_module_get_default()` on `"gio-proxy-resolver"`; URI validation in lookup APIs (`g_uri_is_valid`); fallback tagged-task path in async invalid-URI case.
- **Dependencies:** GIOModule extension system, `GTask`, async result APIs.
- **Integration role:** Central policy lookup abstraction feeding proxy enumeration and socket client behavior.
- **Risks:** Resolver plugins must guarantee error-on-NULL semantics; callers pass full URI correctness burden to this layer.
- **Study notes:** Default resolver is module-selected and verified by `is_supported`.

### `sources/desktop/glib/gio/gproxyresolver.h`
- **Purpose:** Public interface definition for proxy resolvers.
- **Important symbols/config:** `G_PROXY_RESOLVER_EXTENSION_POINT_NAME` = `"gio-proxy-resolver"`; vfunc table `is_supported`, `lookup`, async pair.
- **Dependencies:** GIO core async and cancellable types.
- **Integration role:** Contract for environment-specific proxy policy providers.
- **Risks:** Incorrect plugin implementation can break all proxy decisions process-wide.
- **Study notes:** Pair with `gproxyresolverportal.c` and glib-networking providers for concrete behavior.

### `sources/desktop/glib/gio/gproxyresolverportal.c`
- **Purpose:** Portal-backed `GProxyResolver` implementation for sandboxed environments.
- **Important symbols/config:** Registers implementation name `"portal"` with priority 90; lazily creates `GXdpProxyResolver` DBus proxy to `org.freedesktop.portal.Desktop`; `network_available` gate forces `direct://` when sandbox has no network.
- **Dependencies:** Generated `xdp-dbus.h`, portal support helpers (`glib_should_use_portal()`, `glib_network_available_in_sandbox()`), `GTask`.
- **Integration role:** Default candidate on systems where portal mediation is needed; feeds URI→proxy list lookup through desktop portal.
- **Risks:** Uses `g_assert(resolver->resolver)` after lazy init; failures become hard assertions in lookup paths; async lookup returns direct-only override in offline sandbox.
- **Study notes:** `is_supported()` checks DBus name owner, not just ability to construct proxy object.

### `sources/desktop/glib/gio/gproxyresolverportal.h`
- **Purpose:** Declares portal resolver GObject type.
- **Important symbols/config:** Standard type macros and `g_proxy_resolver_portal_get_type()`.
- **Dependencies:** `glib-object`, `gio`.
- **Integration role:** Internal module type declaration used by registration code.
- **Risks:** No extra API; all behavior is interface-driven.
- **Study notes:** Minimal header intentionally hides implementation details.

### `sources/desktop/glib/gio/gregistrysettingsbackend.c`
- **Purpose:** Windows `GSettingsBackend` using Registry storage with change monitoring and local cache.
- **Important symbols/config:** `GRegistrySettingsBackend` fields (`base_key/path`, cache tree, watch thread state); construct-only property `registry-key` (since 2.78); watch thread protocol (`WATCH_THREAD_*` messages), max watches `MAX_WATCHES=64`; type mapping (DWORD/QWORD/SZ) and variant stringify/parse fallback.
- **Dependencies:** Win32 registry/thread primitives (`Reg*`, `CreateThread`, `WaitForMultipleObjects`, `CRITICAL_SECTION`), GLib/GSettings backend internals, GIOModule extension registration (`"registry"` backend).
- **Integration role:** Platform-specific persistent settings backend for Windows; synchronizes registry changes into GSettings signals.
- **Risks:** High concurrency complexity (main thread + watch thread + cache refcounting); lossy type representation for many variants (stringified) can cause spurious change notifications; write updates cache before registry write success; watch limit hard cap.
- **Study notes:** Critical paths are `registry_cache_update()` diff engine, `watch_thread_function()` event loop, and subscribe/unsubscribe message handshake; comments document many intentional tradeoffs.

### `sources/desktop/glib/gio/gregistrysettingsbackend.h`
- **Purpose:** Public constructor declaration for registry settings backend.
- **Important symbols/config:** `g_registry_settings_backend_new(const gchar *registry_key)` (since 2.78).
- **Dependencies:** `gio/gsettingsbackend.h`.
- **Integration role:** Entry point for explicit backend selection/creation on Windows.
- **Risks:** Caller-provided registry root/path validity checked at runtime.
- **Study notes:** Very small API surface; operational behavior is implementation-heavy.

### `sources/desktop/glib/gio/gremoteactiongroup.c`
- **Purpose:** Implements `GRemoteActionGroup` interface registration and forwarding functions.
- **Important symbols/config:** `g_remote_action_group_activate_action_full()` and `...change_action_state_full()` forward to interface vfuncs with platform-data argument.
- **Dependencies:** Action interfaces (`GActionGroup`, `GAction`), concrete users like `GDBusActionGroup`.
- **Integration role:** Adds transport-context-aware action invocation path for cross-process/action-export scenarios.
- **Risks:** No local validation of `platform_data` type/non-NULL in wrapper; correctness delegated to implementations/callers.
- **Study notes:** Contains duplicate `#include "config.h"` (harmless but notable hygiene issue).

### `sources/desktop/glib/gio/gremoteactiongroup.h`
- **Purpose:** Public interface definition for remote-capable action groups.
- **Important symbols/config:** Vfuncs `activate_action_full` / `change_action_state_full`; exported helper APIs.
- **Dependencies:** GIO action types and `GVariant`.
- **Integration role:** ABI contract enabling platform data propagation with action invocations.
- **Risks:** Mis-implemented backends could silently drop or mis-handle platform data.
- **Study notes:** Designed as additive interface on top of `GActionGroup`.

### `sources/desktop/glib/gio/gresolver.c`
- **Purpose:** Core abstract DNS resolver API implementation, shared logic, default resolver singleton, and convenience wrappers.
- **Important symbols/config:** Default resolver is `GThreadedResolver` with timeout 30000ms; property `timeout` (since 2.78); Unix `reload` signaling via `_PATH_RESCONF` mtime; localhost special-casing to loopback; duplicate address filtering; service lookup maps SRV records to `GSrvTarget`.
- **Dependencies:** GObject, async (`GTask`/legacy async result), networking internals, threaded resolver subclass, platform socket/DNS APIs.
- **Integration role:** Central DNS abstraction used by network connectables, proxy enumeration fallback DNS, and service discovery.
- **Risks:** Mixed legacy/new async error paths increase complexity; locale/IDNA conversion failures produce generic invalid-host/domain errors; duplicate filtering is O(n²) (acceptable for small result sets).
- **Study notes:** Key flow is `lookup_by_name_real()`/`lookup_by_name_async_real()` plus special pre-resolution path in `handle_ip_address_or_localhost()`.

### `sources/desktop/glib/gio/gresolver.h`
- **Purpose:** Public `GResolver` class and API declaration.
- **Important symbols/config:** `GResolverNameLookupFlags` (`IPV4_ONLY`, `IPV6_ONLY`); vfunc-rich `GResolverClass`; error domain `G_RESOLVER_ERROR`.
- **Dependencies:** GIO core types (`GInetAddress`, `GCancellable`, async result, `GVariant`-record APIs indirectly).
- **Integration role:** Stable API contract for DNS operations and subclass implementations.
- **Risks:** Subclass authors must implement many paired sync/async methods consistently.
- **Study notes:** New timeout APIs and with-flags lookup are the notable modern extensions.

### `sources/desktop/glib/gio/gresource-tool.c`
- **Purpose:** CLI utility `gresource` for inspecting/extracting compiled GResource data from resource bundles or ELF sections.
- **Important symbols/config:** Commands `sections`, `list`, `details`, `extract`, `help`; optional `--section`; conditional ELF-path (`USE_LIBELF` when both `libelf` and `mmap` available); recursive resource listing via `g_resource_enumerate_children`.
- **Dependencies:** GIO resource APIs, GLib CLI/string/file APIs, optional `libelf`/`gelf` + `mmap`, i18n (`gettext`).
- **Integration role:** Developer tooling for debugging/inspection of embedded resources in binaries/shared libs or standalone `.gresource` blobs.
- **Risks:** Section extraction uses mmap and assumes valid section content; weak error granularity for malformed inputs; no streaming safeguards beyond simple truncation check on stdout write.
- **Study notes:** Good reference for how `.gresource.<name>` ELF sections are discovered and converted into `GResource` objects.

