# Research: sources/multimedia/wireplumber/lib/wp/proxy-interfaces.c

Source group: `group-026360-0dd21321f9e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/lib/wp/properties.c`
- **Purpose:** Implements `WpProperties`, a refcounted GLib boxed wrapper over PipeWire `pw_properties` / `spa_dict` for property transport, mutation, iteration, and conversion.
- **Key symbols/config:** `FLAG_IS_DICT` (immutable dict wrapper), `FLAG_NO_OWNERSHIP` (borrowed native pointer), `wp_properties_ensure_unique_owner()`, `wp_properties_unref_and_take_pw_properties()`, `WpPropertiesItem` + iterator methods.
- **Dependencies:** GLib refcount/boxed/`GValue`, PipeWire `pw_properties_*`, SPA `spa_dict_*`, WirePlumber iterator + `WpSpaJson`.
- **Integration role:** Core glue type used across proxy/session/settings APIs for safe-ish property exchange with native PipeWire structs.
- **Risks:** Borrowed wrappers can dangle if external owner frees native structs; mutating APIs reject dict/borrowed cases (`-EINVAL`); iterator items rely on underlying dict stability; `wp_properties_matches()` appears to call `g_pattern_match_simple()` with reversed pattern/value vs its own comment.
- **Study notes:** Track ownership path (`new_wrap` vs `new_take` vs copy); use `ensure_unique_owner()` before mutation/steal.

## `sources/multimedia/wireplumber/lib/wp/properties.h`
- **Purpose:** Public API for `WpProperties` lifecycle, update/add variants, typed iteration, conversion, sorting, matching.
- **Key symbols/config:** `WP_TYPE_PROPERTIES`, `WP_TYPE_PROPERTIES_ITEM`, varargs APIs (`*_new`, `*_setf`, `*_update_keys`), cleanup macros.
- **Dependencies:** `defs.h`, `iterator.h`, `spa-json.h`, forward-declared PipeWire/SPA structs.
- **Integration role:** Stable contract used by other WirePlumber objects to avoid direct `pw_properties` handling.
- **Risks:** Varargs + null termination requirements are easy misuse points.
- **Study notes:** API separates “update existing/overwrite” vs “add only if absent”; check semantics before choosing.

## `sources/multimedia/wireplumber/lib/wp/proxy-interfaces.c`
- **Purpose:** Defines `WpPipewireObject` interface defaults, properties/signals, and thin forwarding wrappers to iface vfuncs.
- **Key symbols/config:** Interface properties `native-info`, `properties`, `param-info`; signal `params-changed`; async/sync param APIs.
- **Dependencies:** `WpProxy`, `WpProperties`, `WpSpaPod`, GLib async patterns (`GAsyncResult`, callbacks).
- **Integration role:** Common abstraction for node/port/device-like proxies exposing PipeWire info + params.
- **Risks:** Sync param enumeration may return stale cached params; callers must respect feature prerequisites (`INFO`, param features).
- **Study notes:** Wrapper methods mostly enforce type/vfunc presence; real behavior lives in implementing proxy classes.

## `sources/multimedia/wireplumber/lib/wp/proxy-interfaces.h`
- **Purpose:** Declares `WpPipewireObject` interface and its vfunc table/public methods.
- **Key symbols/config:** `G_DECLARE_INTERFACE`, vfuncs for `get_*`, `enum_params*`, `set_param`.
- **Dependencies:** `proxy.h`, `properties.h`, `spa-pod.h`.
- **Integration role:** Interface boundary between generic policy code and concrete PipeWire proxy implementations.
- **Risks:** Implementers must satisfy async finish contract pairing (`enum_params`/`enum_params_finish`).
- **Study notes:** `param-info` shape is `a{ss}` with `"r"/"w"` flags encoded as strings.

## `sources/multimedia/wireplumber/lib/wp/proxy.c`
- **Purpose:** Implements abstract `WpProxy` base class lifecycle around `struct pw_proxy`.
- **Key symbols/config:** Private `pw_proxy` + `spa_hook listener`; feature bit `WP_PROXY_FEATURE_BOUND`; signals `pw-proxy-created/destroyed`, `bound`, `error`; event handlers `proxy_event_*`.
- **Dependencies:** PipeWire proxy/event API, SPA hook/result utilities, `WpObject` feature activation/deactivation.
- **Integration role:** Foundation for all PipeWire-backed objects; centralizes binding/error/destroy feature transitions.
- **Risks:** Error path destroys unbound proxy aggressively; event ordering can matter for subclass logic; pointer becomes NULL post-destroy and consumers must handle that.
- **Study notes:** `wp_proxy_set_pw_proxy()` is subclass-only handoff point and emits creation signal immediately after listener install.

## `sources/multimedia/wireplumber/lib/wp/proxy.h`
- **Purpose:** Public type/feature definitions and API for `WpProxy`.
- **Key symbols/config:** `WpProxyFeatures` enum (`BOUND`, `WP_PIPEWIRE_OBJECT_FEATURE_*`, minimal/all masks), `WpProxyClass` fields `pw_iface_type/version`.
- **Dependencies:** `object.h`, forward `struct pw_proxy`.
- **Integration role:** Common feature vocabulary for proxy activation and pipewire-object capabilities.
- **Risks:** Feature masks are contract-critical; mismatched activation expectations can break higher-level logic.
- **Study notes:** `WP_PROXY_FEATURE_CUSTOM_START` reserves subclass feature space.

## `sources/multimedia/wireplumber/lib/wp/session-item.c`
- **Purpose:** Implements abstract `WpSessionItem` orchestration object with configurable properties and feature transitions (`ACTIVE`, `EXPORTED`).
- **Key symbols/config:** Transition steps `STEP_ACTIVATE/STEP_EXPORT`; class vfuncs `configure/reset/get_associated_proxy/enable_*/disable_*`; internal stored `WpProperties`.
- **Dependencies:** `WpObject` transition system, `WpCore` registry hooks, `WpProxy`, `WpProperties`.
- **Integration role:** High-level policy objects managing one or more low-level proxies/resources.
- **Risks:** Missing subclass vfuncs trigger invariant activation errors; configured state is only `properties != NULL`; deferred proxy-destroy handling depends on core idle loop availability.
- **Study notes:** `wp_session_item_set_properties()` enforces unique ownership to avoid shared mutable property bags.

## `sources/multimedia/wireplumber/lib/wp/session-item.h`
- **Purpose:** Declares `WpSessionItem` base type, feature flags, vfunc contract, and helper APIs.
- **Key symbols/config:** `WP_SESSION_ITEM_FEATURE_ACTIVE/EXPORTED`; APIs for configure/reset, associated proxy lookup, registry register/remove, property access.
- **Dependencies:** `object.h`, `proxy.h`, `properties.h`.
- **Integration role:** Standard extension point for modules implementing policy-managed session entities.
- **Risks:** Subclasses must implement lifecycle hooks consistently with activation model.
- **Study notes:** `get_associated_proxy()` is typed by requested proxy `GType`, enabling polymorphic lookup.

## `sources/multimedia/wireplumber/lib/wp/settings.c`
- **Purpose:** Implements `WpSettings` service backed by PipeWire metadata triplet: current settings, schema, persistent saved settings.
- **Key symbols/config:** `WpSettingsSpec` parsing/validation (`bool/int/float/string/array/object`), `WpSettingsItem`, `WP_SETTINGS_SCHEMA_METADATA_NAME_PREFIX`, persistent prefix, feature `WP_SETTINGS_LOADED`.
- **Dependencies:** `WpCore`, `WpMetadata`, `WpObjectManager`, `WpSpaJson`, GLib hash tables/closures/weak refs.
- **Integration role:** Central runtime settings plane for modules/scripts with validation, persistence, subscriptions, and iteration.
- **Risks:** Load completion waits for all 3 metadata objects (can stall feature activation); `reset_all/save_all` call functions that mutate the same hash table during `g_hash_table_foreach`; callback invocation can re-enter API and affect callback array iteration behavior.
- **Study notes:** Local hash tables are authoritative cache to avoid metadata sync lag; `set()` validates against schema before writing metadata.

## `sources/multimedia/wireplumber/lib/wp/settings.h`
- **Purpose:** Public API for settings/spec types, subscriptions, CRUD, persistence helpers, and iteration.
- **Key symbols/config:** `WpSettingsSpecType`, prefix macros, `WpSettingsChangedCallback`, `WP_SETTINGS_LOADED`.
- **Dependencies:** `object.h`, `spa-json.h`.
- **Integration role:** Stable external interface for policy code and scripting bindings to query/update WirePlumber settings.
- **Risks:** Consumers must pass valid JSON values (`WpSpaJson`) matching schema type/range constraints.
- **Study notes:** `wp_settings_get()` falls back to schema default when runtime value absent.

## `sources/multimedia/wireplumber/lib/wp/si-factory.c`
- **Purpose:** Implements `WpSiFactory` abstraction and simple factory helper for constructing `WpSessionItem` instances.
- **Key symbols/config:** Factory name stored as `GQuark`; lookup via `wp_core_find_object`; helper `wp_session_item_make()`; concrete `WpSimpleSiFactory`.
- **Dependencies:** `WpCore`, `WpSessionItem`, GLib object/quark APIs.
- **Integration role:** Pluggable construction registry for session-item implementations loaded by modules.
- **Risks:** `wp_si_factory_new_simple()` expects static factory name (`g_quark_from_static_string`); non-static strings violate expectation.
- **Study notes:** Simple factory just `g_object_new(si_type, "core", core, NULL)`.

## `sources/multimedia/wireplumber/lib/wp/si-factory.h`
- **Purpose:** Declares factory base class and helper API.
- **Key symbols/config:** `WpSiFactoryClass::construct`, `wp_si_factory_find()`, `wp_session_item_make()`.
- **Dependencies:** `core.h`, `session-item.h`.
- **Integration role:** Public registration/lookup contract for module-provided item factories.
- **Risks:** Factory names are identity keys; collisions/registration ordering affect resolution.
- **Study notes:** Derivable base allows custom construction logic beyond simple GType instantiation.

## `sources/multimedia/wireplumber/lib/wp/si-interfaces.c`
- **Purpose:** Defines session-item interfaces: `WpSiAdapter`, `WpSiLinkable`, `WpSiLink`, `WpSiAcquisition`, plus default behaviors and wrapper calls.
- **Key symbols/config:** Signals `adapter-ports-state-changed`, `link-properties-changed`; async adapter format setters; acquisition async acquire/release.
- **Dependencies:** `session-item.h`, `properties.h`, `spa-pod.h`, `GVariant`, async GLib interfaces.
- **Integration role:** Shared capability contracts used to link/configure graph items under policy control.
- **Risks:** Wrapper methods require iface vfuncs; missing implementations fail fast; docs/signature around adapter signal parameters should be checked against actual `g_signal_new` args.
- **Study notes:** `WpSiLinkable::get_ports` returns `a(uuu)` tuples with context-driven variants (`monitor`, `control`, `reverse`).

## `sources/multimedia/wireplumber/lib/wp/si-interfaces.h`
- **Purpose:** Public declarations for session-item interfaces and related enums.
- **Key symbols/config:** `WpSiAdapterPortsState`, interface vfunc tables, async acquire/format APIs.
- **Dependencies:** `session-item.h`, `properties.h`, `spa-pod.h`.
- **Integration role:** Typed API surface for complex policy/linking subsystems.
- **Risks:** Async finish methods are mandatory for robust error propagation; callers must honor transfer annotations.
- **Study notes:** `WpSiLink` exposes both registration info and live link properties, separating static registration from mutable state.

## `sources/multimedia/wireplumber/lib/wp/spa-json.c`
- **Purpose:** Implements `WpSpaJson` value wrapper, incremental `WpSpaJsonBuilder`, streaming `WpSpaJsonParser`, and iterator utilities over SPA JSON tokens.
- **Key symbols/config:** Ownership flag `FLAG_NO_OWNERSHIP`; constructors (`new_from_string`, `new_wrap*`, primitives, array/object varargs), parser variants (`new_array/object/undefined`), builder APIs (`add_*`, `end`).
- **Dependencies:** SPA JSON helpers (`spa_json_*`), GLib boxed/ref APIs, WirePlumber iterator.
- **Integration role:** Core JSON abstraction used by settings and property update paths, enabling both cheap wrapping and safe copies.
- **Risks:** Wrap constructors require backing memory lifetime management by caller; varargs format APIs are type-unsafe if misused; nested parsing uses recursion (`check_nested_size`) and may be expensive on deeply nested/untrusted inputs; object lookup helper is iterator-reset based (can be O(n*m)).
- **Study notes:** `new_undefined` is for non-standard JSON-like streams (e.g., config fragments) and intentionally does not auto-enter object/array containers.

## `sources/multimedia/wireplumber/lib/wp/spa-json.h`
- **Purpose:** Public API definitions for JSON value, builder, parser, and iterator facilities.
- **Key symbols/config:** Types `WP_TYPE_SPA_JSON`, `WP_TYPE_SPA_JSON_BUILDER`, `WP_TYPE_SPA_JSON_PARSER`; varargs parse/build contracts; autoptr cleanup macros.
- **Dependencies:** `gio/gio.h`, `defs.h`, `iterator.h`, forward `struct spa_json`.
- **Integration role:** Widely shared utility API for JSON typed transport and parsing across WirePlumber subsystems.
- **Risks:** Many APIs rely on caller-correct format strings and ownership discipline.
- **Study notes:** Prefer copy constructors when lifetime is uncertain; use wrap variants only when source buffer lifetime is guaranteed.

