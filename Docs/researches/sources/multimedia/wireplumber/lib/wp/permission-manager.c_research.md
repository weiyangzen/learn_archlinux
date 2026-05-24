# Research: sources/multimedia/wireplumber/lib/wp/permission-manager.c

Source group: `group-026359-163d6f1aea7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/lib/wp/log.c`
- **Purpose:** Core WirePlumber logging backend; unifies GLib logs, WirePlumber topic logs, and PipeWire/SPA logs.
- **Important symbols/configuration:** `log_state`, `log_level_info[]`, `wp_log_set_level()`, `parse_log_level()` (`WIREPLUMBER_DEBUG` grammar), `wp_log_writer_default()`, `wp_spa_log_get_instance()`. Default level is MESSAGE; `conn.*` trace is disabled by default.
- **Dependencies:** GLib logging/writer APIs, PipeWire (`pw_log_*`), SPA log/topic interfaces, SPA pod debug helpers.
- **Integration role:** Initialized by `wp_log_init()` from `wp_init()`; can install GLib writer, inject SPA log interface into PipeWire, and force `PIPEWIRE_DEBUG`.
- **Risks:** Global mutable state with mixed lock/no-lock reads; formatting path uses static `spa_dbg_str`; journal/stream formatting assumes valid `stderr`; level-pattern parsing failures silently fallback after warning.
- **Study notes:** Trace how `WpLogTopic.flags` gets level masks (`wp_log_topic_init/register/update`) and how topic patterns affect both WirePlumber and PipeWire logging.

## `sources/multimedia/wireplumber/lib/wp/log.h`
- **Purpose:** Public logging API/macros and log-topic declaration utilities.
- **Important symbols/configuration:** `WP_LOG_LEVEL_TRACE`, `WpLogTopic`, topic macros (`WP_DEFINE_LOCAL_LOG_TOPIC`, `WP_LOG_TOPIC_*`), convenience macros (`wp_debug`, `wp_warning_object`, etc.), `wp_logt_checked()`.
- **Dependencies:** GLib types/macros, WirePlumber defs.
- **Integration role:** Every source file defines a local topic and uses these macros; optional `WP_USE_LOCAL_LOG_TOPIC_IN_G_LOG` can force GLib domain to local topic.
- **Risks:** Macro-heavy API (side effects/order assumptions); `WP_LOG_LEVEL_TRACE` tied to GI workaround and static assert.
- **Study notes:** Understand `wp_log_topic_is_enabled()` lazy init path before using low-level checked log functions.

## `sources/multimedia/wireplumber/lib/wp/meson.build`
- **Purpose:** Builds the `libwireplumber` library, generated headers/enums, and pkg-config metadata.
- **Important symbols/configuration:** `wp_lib_sources`, `wp_lib_headers`, generated `wpenums`, `wpversion.h`, `wpbuildbasedirs.h`, library target `wireplumber-${api_version}`.
- **Dependencies:** GLib/GObject/GIO/GModule, PipeWire, libintl; Meson `gnome.mkenums_simple`.
- **Integration role:** Defines install headers, shared library ABI/versioning (`soversion`, `version`), and `declare_dependency()` for internal consumers.
- **Risks:** Source/header list is manual (drift risk when files are added/removed); generated headers affect API surface.
- **Study notes:** Map which public headers are installed vs private sources to understand intended API boundaries.

## `sources/multimedia/wireplumber/lib/wp/metadata.c`
- **Purpose:** Implements remote metadata proxy (`WpMetadata`) and local metadata implementation/export (`WpImplMetadata`).
- **Important symbols/configuration:** metadata cache (`struct item`, `pw_array`), `metadata_event_property()`, feature flow (`WP_METADATA_FEATURE_DATA`), iterators/find/set/clear APIs, `changed` signal.
- **Dependencies:** PipeWire metadata interfaces (`pw_metadata`, `pw_impl_metadata`), core sync, object/proxy activation framework.
- **Integration role:** Remote metadata objects are registry-managed; local impl can be created and exported via core.
- **Risks:** Cache stores raw string copies but iterator item object exposes pointers into cache entries; cache mutation can invalidate prior views. `metadata_iterator_fold()` appears to use `it_data->item` instead of loop variable `i` (possible correctness bug).
- **Study notes:** Follow activation steps (`STEP_BIND`, `STEP_CACHE`) and sync completion path to understand when metadata is “ready”.

## `sources/multimedia/wireplumber/lib/wp/metadata.h`
- **Purpose:** Public API for metadata access, mutation, iteration, and local metadata implementation creation.
- **Important symbols/configuration:** `WpMetadataItem`, `WP_METADATA_FEATURE_DATA`, `wp_metadata_*` APIs, `WpImplMetadata` constructors.
- **Dependencies:** `WpGlobalProxy`, iterator/object model, properties/core types.
- **Integration role:** Consumer-facing contract used by object manager clients and components needing metadata inspection/updates.
- **Risks:** Read APIs assume feature activation discipline; values are cache-based and may lag server until round-trip.
- **Study notes:** Treat iterator/find results as snapshot-like cached data, not strict live state.

## `sources/multimedia/wireplumber/lib/wp/module.c`
- **Purpose:** Loads PipeWire modules in-process via `WpImplModule`.
- **Important symbols/configuration:** construct-only props (`core`, `name`, `arguments`, `properties`), `pw_context_load_module()`, `pw_impl_module_events.free`.
- **Dependencies:** PipeWire impl API (`pw_impl_module`), WirePlumber core/properties wrappers.
- **Integration role:** Utility object for module lifecycle management from WirePlumber code.
- **Risks:** Property setter for `PROP_PROPERTIES` can overwrite without unref of previous pre-load value (leak risk). Uses pointer property for core. Error message typo (“loading warnings”).
- **Study notes:** Constructor does real loading work; object creation may fail and `wp_impl_module_load()` returns `NULL`.

## `sources/multimedia/wireplumber/lib/wp/module.h`
- **Purpose:** Minimal public API for `WpImplModule`.
- **Important symbols/configuration:** `WP_TYPE_IMPL_MODULE`, `wp_impl_module_load()`.
- **Dependencies:** `core.h`, `properties.h`, GLib object system.
- **Integration role:** Entry point for loading PipeWire modules from libwp consumers.
- **Risks:** Thin API exposes little lifecycle control beyond object ownership.
- **Study notes:** Main behavior is in constructor/property handling in `.c`.

## `sources/multimedia/wireplumber/lib/wp/node.c`
- **Purpose:** Implements remote `WpNode` proxy and local/exportable `WpImplNode`.
- **Important symbols/configuration:** node info properties (`state`, port counts), signals (`state-changed`, `ports-changed`), `WP_NODE_FEATURE_PORTS`, port-tracking object manager, command sending.
- **Dependencies:** PipeWire node APIs, `WpPwObjectMixin`, object manager/interest/iterator, core/proxy activation.
- **Integration role:** Central abstraction for graph nodes; supports both discovered nodes and locally-created nodes/factory nodes.
- **Risks:** Feature-dependent APIs require correct activation or return defaults/fail. Port count from registry may differ from node info by design.
- **Study notes:** Distinguish remote `WpNode` (registry proxy) vs `WpImplNode` (local impl exported on `WP_PROXY_FEATURE_BOUND`).

## `sources/multimedia/wireplumber/lib/wp/node.h`
- **Purpose:** Public node API/types.
- **Important symbols/configuration:** `WpNodeState`, `WP_NODE_FEATURE_PORTS`, APIs for factory creation, port enumeration/lookup, command send, `WpImplNode` constructors.
- **Dependencies:** global-proxy, port, iterator, object-interest.
- **Integration role:** Contract for node inspection/control and local node export workflows.
- **Risks:** Many functions require activated features; misuse yields guarded failures.
- **Study notes:** Use filtered iterators/lookup with `WpObjectInterest` for efficient port queries.

## `sources/multimedia/wireplumber/lib/wp/object-interest.c`
- **Purpose:** Defines interest/constraint system used to match objects/properties.
- **Important symbols/configuration:** `WpObjectInterest`, constraint types/verbs, validation (`wp_object_interest_validate()`), matching (`*_matches_full()`), conversion helpers, defined-value extraction.
- **Dependencies:** GLib `GVariant`, GObject property system, PipeWire properties wrapper, session item/global proxy helpers.
- **Integration role:** Core filter primitive for object managers, permission manager rules, and lookup APIs.
- **Risks:** Numeric string conversion accepts `strto*` behavior with limited semantic validation; deferred validation means invalid interests can exist until first use.
- **Study notes:** Understand `WpInterestMatch` bitmask semantics; `CHECK_ALL` changes diagnostic fidelity and cost.

## `sources/multimedia/wireplumber/lib/wp/object-interest.h`
- **Purpose:** Public definitions for interest matching DSL.
- **Important symbols/configuration:** `WpConstraintType`, `WpConstraintVerb`, `WpInterestMatch`, `WpInterestMatchFlags`, constructor/match APIs.
- **Dependencies:** GLib, WirePlumber defs/properties.
- **Integration role:** Shared filtering contract across libwp.
- **Risks:** Varargs constructor is powerful but type-fragile.
- **Study notes:** Prefer `*_full` APIs when you need explicit property contexts or mismatch diagnostics.

## `sources/multimedia/wireplumber/lib/wp/object-manager.c`
- **Purpose:** Tracks and exposes objects/globals matching declared interests; emits lifecycle signals.
- **Important symbols/configuration:** `interests`, `features` map, `objects`, install state (`installed`, `pending_objects`, `changed`), iterator/lookup APIs, async activation callback `on_proxy_ready`.
- **Dependencies:** `WpObjectInterest`, `WpRegistry` internals, `WpCore`, proxy/object activation system.
- **Integration role:** Primary discovery/cache mechanism used throughout WirePlumber components.
- **Risks:** Stores managed objects without owning refs (lifetime coupling to registry/core paths); readiness logic is asynchronous and subtle (`installed` vs `objects-changed`).
- **Study notes:** Important behavior: `request_object_features()` can force INFO activation to evaluate PW property constraints safely.

## `sources/multimedia/wireplumber/lib/wp/object-manager.h`
- **Purpose:** Public API for object manager setup, interest declaration, feature requests, iteration, and lookup.
- **Important symbols/configuration:** `wp_object_manager_add_interest[_full]`, `request_object_features`, `new_iterator`, `new_filtered_iterator[_full]`, `lookup[_full]`.
- **Dependencies:** object/iterator/interest types.
- **Integration role:** Main API consumers use after installing on `WpCore`.
- **Risks:** Private helper APIs are exposed in header for internal use; external misuse would break invariants.
- **Study notes:** `is_installed()` should gate consumers needing complete initial population.

## `sources/multimedia/wireplumber/lib/wp/object.c`
- **Purpose:** Base class implementing feature activation/deactivation transition queueing for all `WpObject` subclasses.
- **Important symbols/configuration:** private state (`ft_active`, transition queue, ongoing transition ref), `WpFeatureActivationTransition`, `wp_object_activate*`, `wp_object_update_features()`, `wp_object_abort_activation()`.
- **Dependencies:** transition framework, core idle scheduling, GLib object lifecycle.
- **Integration role:** Foundational async state machine used by proxies/plugins/permission manager/etc.
- **Risks:** Subclass contract is strict; forgetting `wp_object_update_features()` can stall queued transitions. Dispose/finalize assumptions rely on correct transition cleanup.
- **Study notes:** Activation calls are serialized; understanding queue + idle advancement is key to debugging feature readiness.

## `sources/multimedia/wireplumber/lib/wp/object.h`
- **Purpose:** Public base-object and feature activation API.
- **Important symbols/configuration:** `WpObjectFeatures`, `WP_OBJECT_FEATURES_ALL`, activation/deactivation/test/getters, subclass hooks in `WpObjectClass`.
- **Dependencies:** transition type, forward `WpCore`.
- **Integration role:** Uniform contract for feature-driven async readiness across libwp object types.
- **Risks:** Bitmask features are subclass-defined; callers must know per-type semantics.
- **Study notes:** Use `test_active_features()` defensively before accessing feature-backed data.

## `sources/multimedia/wireplumber/lib/wp/permission-manager.c`
- **Purpose:** Implements permission policy engine that updates PipeWire client permissions as objects/clients/matches change.
- **Important symbols/configuration:** `WpPermissionManager` (`default_perms`, `core_perms`, `matches`, client list), `PermissionMatch` (closure/interest/rules), `build_permissions_array()`, `update_client_permissions()`.
- **Dependencies:** PipeWire permission model, object manager, object-interest matching, JSON rules utilities, client/global proxy APIs.
- **Integration role:** Active policy component (`WP_PERMISSION_MANAGER_LOADED`) watching globals and re-pushing permission arrays to tracked clients.
- **Risks:** Complexity is O(clients × objects × matches) plus quadratic merge pass; malformed JSON rules degrade to warnings; callback closures can inject expensive/dynamic logic.
- **Study notes:** Rules path uses `set-permissions` actions and accumulates perms; default/core/object-specific permissions are unioned by object ID.

## `sources/multimedia/wireplumber/lib/wp/permission-manager.h`
- **Purpose:** Public permission manager API and callback contract.
- **Important symbols/configuration:** `WP_PERMISSION_MANAGER_LOADED`, `WpPermissionMatchCallback`, APIs to set defaults/core perms, add/remove matches, force update.
- **Dependencies:** object-interest/global-proxy/object base types.
- **Integration role:** External policy code uses this to define permission strategies.
- **Risks:** Header metadata typo in author email; API depends on activation state for effect.
- **Study notes:** Match IDs are returned for later removal; closures/callbacks allow per-client dynamic permissions.

## `sources/multimedia/wireplumber/lib/wp/plugin.c`
- **Purpose:** Abstract base for daemon plugins with standard enable/disable lifecycle.
- **Important symbols/configuration:** plugin name property (stored as quark), `WP_PLUGIN_FEATURE_ENABLED`, activation step `STEP_ENABLE`, `wp_plugin_find()`.
- **Dependencies:** `WpObject` activation framework, core object lookup.
- **Integration role:** Modules register plugin objects; daemon activates them after core/discovery readiness.
- **Risks:** Plugin subclasses must explicitly mark feature active or return transition error; otherwise activation hangs/fails.
- **Study notes:** `wp_plugin_find()` uses quark equality and `wp_core_find_object()` predicate.

## `sources/multimedia/wireplumber/lib/wp/plugin.h`
- **Purpose:** Public plugin base type and feature definitions.
- **Important symbols/configuration:** `WpPluginFeatures`, virtual methods `enable/disable`, `wp_plugin_find()`, `wp_plugin_get_name()`.
- **Dependencies:** `object.h`.
- **Integration role:** Extension contract for in-daemon functionality modules.
- **Risks:** Only one default feature defined; advanced plugins may need custom object-class activation overrides.
- **Study notes:** Keep enable logic async-safe via transition completion semantics.

## `sources/multimedia/wireplumber/lib/wp/port.c`
- **Purpose:** Implements remote `WpPort` proxy over PipeWire port interface.
- **Important symbols/configuration:** mixin-driven feature activation/event handling, `wp_port_get_direction()`.
- **Dependencies:** PipeWire port events/API, `WpPwObjectMixin`, logging.
- **Integration role:** Used directly and via `WpNode` port feature management.
- **Risks:** Direction getter requires INFO feature; otherwise guarded failure/default.
- **Study notes:** Most behavior is delegated to object mixin; file is mostly glue plus port-specific enum params.

## `sources/multimedia/wireplumber/lib/wp/port.h`
- **Purpose:** Public port API and direction enum.
- **Important symbols/configuration:** `WpDirection`, `WP_TYPE_PORT`, `wp_port_get_direction()`.
- **Dependencies:** global-proxy base.
- **Integration role:** Lightweight consumer-facing representation of PipeWire ports.
- **Risks:** Enum semantics are simple but depend on activated info.
- **Study notes:** Usually consumed through node port iterators/lookups.

## `sources/multimedia/wireplumber/lib/wp/proc-utils.c`
- **Purpose:** Process inspection helper (`WpProcInfo`) reading `/proc/<pid>` details.
- **Important symbols/configuration:** `WpProcInfo` fields (`pid`, `parent`, `cgroup`, `args[]`), `MAX_ARGS=1024`, `wp_proc_utils_get_proc_info()`.
- **Dependencies:** Linux `/proc`, libc file APIs (`openat`, `getline`, `getdelim`), SPA cleanup macro, GLib boxed/refcount patterns.
- **Integration role:** Utility for associating PipeWire/client behavior with process metadata.
- **Risks:** Linux-specific; partial data on permission/race failures; only first cgroup line captured; argument list truncated at `MAX_ARGS`.
- **Study notes:** Function is best-effort and returns a valid object even when data collection fails.

## `sources/multimedia/wireplumber/lib/wp/proc-utils.h`
- **Purpose:** Public API for `WpProcInfo` and process lookup helper.
- **Important symbols/configuration:** boxed type/accessors, autoptr cleanup, `wp_proc_utils_get_proc_info(pid_t)`.
- **Dependencies:** GIO/GLib types.
- **Integration role:** Exposes process metadata in a refcounted, immutable-by-API object form.
- **Risks:** Consumers may assume full data; API does not signal completeness explicitly.
- **Study notes:** Treat empty fields/zero parent as “unavailable” rather than fatal errors.

