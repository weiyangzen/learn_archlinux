# Research: sources/multimedia/wireplumber/lib/wp/event-dispatcher.c

Source group: `group-026358-bb55a44acc3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/wireplumber/lib/wp/base-dirs.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/base-dirs.c)
- **Purpose:** Implements WirePlumber file lookup and directory-priority iteration for config/data/module files.
- **Key symbols/config:** `make_path()`, `lookup_dirs()`, `wp_base_dirs_find_file()`, `wp_base_dirs_new_files_iterator()`, module naming via `WP_BASE_DIRS_FLAG_MODULE`, WirePlumber subdir logic via `WP_BASE_DIRS_FLAG_SUBDIR_WIREPLUMBER`.
- **Dependencies:** GLib path/file APIs, build-time dirs (`BUILD_SYSCONFDIR`, `BUILD_DATADIR`, `BUILD_LIBDIR`), API version macro.
- **Integration role:** Foundation for config loading (`wp_conf_*`) and module/component discovery; enforces override order and filename shadowing rules.
- **Risks/study notes:** Env-dir handling is `else if` (first matching env mode wins, no fallback); iterator intentionally reverses search order to support “low-priority first, higher-priority shadows”.

### [sources/multimedia/wireplumber/lib/wp/base-dirs.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/base-dirs.h)
- **Purpose:** Public flags/API for directory resolution and lookup.
- **Key symbols/config:** `WpBaseDirsFlags`, grouped presets `WP_BASE_DIRS_CONFIGURATION`, `WP_BASE_DIRS_DATA`, `WP_BASE_DIRS_MODULE`; APIs `wp_base_dirs_find_file()`, `wp_base_dirs_new_files_iterator()`.
- **Dependencies:** `defs.h`, `iterator.h`.
- **Integration role:** Contract used by conf/module loaders for predictable search semantics.
- **Risks/study notes:** Docs explicitly state env flag + env var skips remaining sources even on miss; important for troubleshooting “file not found”.

### [sources/multimedia/wireplumber/lib/wp/client.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/client.c)
- **Purpose:** `WpClient` wrapper around PipeWire `pw_client`, including permission updates and property updates.
- **Key symbols/config:** `wp_client_send_error()`, `wp_client_update_permissions[_array]()`, `wp_client_update_properties()`, permission-manager attach/get APIs; weak ref `permission_manager`.
- **Dependencies:** PipeWire client API, pw-object mixin, permission-manager internals.
- **Integration role:** Control surface for per-client policy enforcement and runtime updates.
- **Risks/study notes:** Varargs permission API relies on caller correctness (`n_perm` pairs); permission manager lifecycle is weak-ref based (must manage detach/attach ordering carefully).

### [sources/multimedia/wireplumber/lib/wp/client.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/client.h)
- **Purpose:** Public `WpClient` type and operations.
- **Key symbols/config:** `WP_TYPE_CLIENT`, permission/property update functions, permission manager attach/get.
- **Dependencies:** `global-proxy.h`, `permission-manager.h`.
- **Integration role:** External API used by policy modules and managers.
- **Risks/study notes:** `struct pw_permission` is forward-declared; callers must include correct PipeWire headers when constructing arrays.

### [sources/multimedia/wireplumber/lib/wp/component-loader.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/component-loader.c)
- **Purpose:** Async component loading orchestration via `WpComponentLoader` implementations.
- **Key symbols/config:** `wp_core_load_component()`, `wp_core_load_component_finish()`, internal `wp_component_loader_find()`, async callbacks activating loaded `WpObject`s.
- **Dependencies:** `GTask`, core registry (`wp_core_register_object`), feature tracking (`wp_registry_mark_feature_provided`).
- **Integration role:** Central path for loading profile/module/script components during core activation.
- **Risks/study notes:** Loader must exist for type (core registers internal loader in init); activation failures propagate through task error path.

### [sources/multimedia/wireplumber/lib/wp/component-loader.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/component-loader.h)
- **Purpose:** Interface contract for component loaders and core load API.
- **Key symbols/config:** `WpComponentLoaderInterface` vfuncs `supports_type`, `load`, `load_finish`; `wp_core_load_component*`.
- **Dependencies:** `plugin.h`, `spa-json.h`.
- **Integration role:** Extension point for non-module component types (e.g., scripting backends).
- **Risks/study notes:** Implementers must provide consistent async `load/load_finish` semantics.

### [sources/multimedia/wireplumber/lib/wp/conf.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/conf.c)
- **Purpose:** Loads, maps, parses, merges, and serves WirePlumber config sections (+ `.d` fragments).
- **Key symbols/config:** `wp_conf_open/close/is_open`, `wp_conf_get_section`, `ensure_merged_section`, `OVERRIDE_SECTION_PREFIX`, `as-section` and `no-fragments` properties.
- **Dependencies:** base-dir lookup, SPA JSON parser, json merge utility, PipeWire context parser (`_pw_context_parse_conf_section`).
- **Integration role:** Supplies config to `WpCore`, component loading, and context setup.
- **Risks/study notes:** Fragment parse failures are warning-only (startup continues); old 0.4 config detection is string-based heuristic; merge code path appears to check `if (!merged)` after merge attempt (likely meant `!new_merged`), worth verifying.

### [sources/multimedia/wireplumber/lib/wp/conf.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/conf.h)
- **Purpose:** Public configuration object API.
- **Key symbols/config:** `WpConf` lifecycle/opening, section access/update, PipeWire context-section parsing.
- **Dependencies:** `spa-json.h`, `properties.h`.
- **Integration role:** Primary config ingestion API for core and modules.
- **Risks/study notes:** `wp_conf_get_section()` returns merged JSON snapshot logic from implementation, not raw per-file entries.

### [sources/multimedia/wireplumber/lib/wp/core.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/core.c)
- **Purpose:** Central runtime object: loop integration, PipeWire connect/disconnect, registry/object store, feature activation, async sync barrier.
- **Key symbols/config:** custom `WpLoopSource`, features `WP_CORE_FEATURE_CONNECTED/COMPONENTS`, async task table keyed by PipeWire seq, `wp_core_sync[_closure]`.
- **Dependencies:** PipeWire context/core APIs, registry internals, component loader, conf parser.
- **Integration role:** Backbone for almost all other WP objects; owns context, dispatch context, and component bootstrap.
- **Risks/study notes:** Finalization requires main-context thread assumptions for loop leave; disconnect path completes pending tasks with invariant error; VM-type mapping string for XEN is `"zen"` (possible typo in exposed output).

### [sources/multimedia/wireplumber/lib/wp/core.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/core.h)
- **Purpose:** Public `WpCore` API and feature flags.
- **Key symbols/config:** constructors/clone, connection APIs, property getters/update, idle/timeout helpers, sync barrier, object registry accessors.
- **Dependencies:** `object.h`, `properties.h`, `conf.h`.
- **Integration role:** External control plane for creating and operating a WirePlumber runtime.
- **Risks/study notes:** `wp_core_install_object_manager` is declared here; implementation is elsewhere in tree.

### [sources/multimedia/wireplumber/lib/wp/defs.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/defs.h)
- **Purpose:** Visibility/export/import macros and shared ABI helper macros.
- **Key symbols/config:** `WP_API`, `WP_PRIVATE_API`, `WP_PLUGIN_EXPORT`, `WP_PADDING`.
- **Dependencies:** compiler feature checks.
- **Integration role:** Common ABI contract for all public/private headers.
- **Risks/study notes:** `WP_PRIVATE_API` becomes deprecated outside `BUILDING_WP`, intentionally warning consumers of private API use.

### [sources/multimedia/wireplumber/lib/wp/device.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/device.c)
- **Purpose:** Implements `WpDevice` (remote pw_device proxy) and `WpSpaDevice` (local SPA device wrapper/export/managed-object orchestration).
- **Key symbols/config:** `wp_device_new_from_factory()`, `wp_spa_device_new_from_spa_factory()`, managed object APIs, pending `ObjectConfig` buffering/merge.
- **Dependencies:** PipeWire device/proxy APIs, SPA device events, pw-object mixin, pod/pod-builder utilities.
- **Integration role:** Device monitor integration and controlled child-object lifecycle management.
- **Risks/study notes:** Managed object IDs index directly into arrays (sparse high IDs can grow memory); pending config merge logic is subtle and order-sensitive.

### [sources/multimedia/wireplumber/lib/wp/device.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/device.h)
- **Purpose:** Public APIs for `WpDevice` and `WpSpaDevice`.
- **Key symbols/config:** `WP_SPA_DEVICE_FEATURE_ENABLED`, constructors, managed object getter/store/pending APIs.
- **Dependencies:** `global-proxy.h`.
- **Integration role:** Consumer-facing API for remote and local-device workflows.
- **Risks/study notes:** Pending flow (`set_managed_pending` then `store_managed_object`) is required to preserve early `ObjectConfig` props.

### [sources/multimedia/wireplumber/lib/wp/error.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/error.c)
- **Purpose:** Defines library error domain quark.
- **Key symbols/config:** `wp_domain_library_quark()`.
- **Dependencies:** GLib quark macro.
- **Integration role:** Shared error domain across library APIs.
- **Risks/study notes:** Minimal; stability of domain string matters for external error matching.

### [sources/multimedia/wireplumber/lib/wp/error.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/error.h)
- **Purpose:** Public error domain + error enum.
- **Key symbols/config:** `WP_DOMAIN_LIBRARY`, `WpLibraryErrorEnum`.
- **Dependencies:** `glib.h`, `defs.h`.
- **Integration role:** Standardized error signaling across subsystems.
- **Risks/study notes:** Enum intentionally coarse; callers often need message text/context for diagnostics.

### [sources/multimedia/wireplumber/lib/wp/event-dispatcher.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/event-dispatcher.c)
- **Purpose:** Event queue + hook registration/sorting/execution engine.
- **Key symbols/config:** `sort_hooks()` (before/after dependency topo-sort), eventfd-driven `GSource`, `wp_event_dispatcher_push_event()`, defined-vs-undefined hook tables.
- **Dependencies:** `WpEvent`, `WpEventHook`, core registry, SPA system eventfd.
- **Integration role:** Central policy/event orchestration for hook-driven automation.
- **Risks/study notes:** Cyclic dependencies reject hook registration; dependency matching uses glob patterns; async hook error filter condition may suppress non-cancelled `G_IO_ERROR` cases.

### [sources/multimedia/wireplumber/lib/wp/event-dispatcher.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/event-dispatcher.h)
- **Purpose:** Public dispatcher API.
- **Key symbols/config:** singleton-per-core getter, push/register/unregister APIs, event-type-specific hook iterator.
- **Dependencies:** core/event/event-hook headers.
- **Integration role:** Entry point for modules that produce events or install hooks.
- **Risks/study notes:** Deprecated global hook iterator can be less efficient than event-type-specific API.

### [sources/multimedia/wireplumber/lib/wp/event-hook.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/event-hook.c)
- **Purpose:** Base and built-in hook types: abstract `WpEventHook`, interest-filtered hooks, simple closure hook, async transition hook.
- **Key symbols/config:** dispatcher weak-ref, ordering metadata (`before/after`), `wp_interest_event_hook_add_interest*`, `wp_simple_event_hook_new`, `wp_async_event_hook_new`.
- **Dependencies:** event dispatcher, transition framework, object-interest matching.
- **Integration role:** Provides execution model abstraction for policy logic.
- **Risks/study notes:** Matching-event-type extraction returns `NULL` if any interest lacks `event.type`, causing hook to be treated as undefined (broader dispatch scope).

### [sources/multimedia/wireplumber/lib/wp/event-hook.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/event-hook.h)
- **Purpose:** Public class contracts for hook hierarchy.
- **Key symbols/config:** `WpEventHookClass` vfuncs (`runs_for_event`, `run`, `finish`, `get_matching_event_types`), constructors for simple/async hooks.
- **Dependencies:** `properties.h`, `object-interest.h`.
- **Integration role:** API boundary for custom hook implementations.
- **Risks/study notes:** `WP_PRIVATE_API` on dispatcher getter/setter marks them internal-use despite header visibility.

### [sources/multimedia/wireplumber/lib/wp/event.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/event.c)
- **Purpose:** Boxed `WpEvent` object with priority/properties/source/subject/cancellation and per-event scratch data.
- **Key symbols/config:** `wp_event_new`, `wp_event_stop_processing`, datalist data store, hook collection iterator.
- **Dependencies:** properties merging from subject object properties/global-properties, dispatcher hook iterator.
- **Integration role:** Event payload carrier between producers and dispatcher/hook pipeline.
- **Risks/study notes:** Event name includes pointer and selected props for logging only; hooks list must be recollected each dispatch.

### [sources/multimedia/wireplumber/lib/wp/event.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/event.h)
- **Purpose:** Public event API.
- **Key symbols/config:** creation/refcount/data APIs, cancellation, hook collection and iterator.
- **Dependencies:** `properties.h`, `iterator.h`.
- **Integration role:** Contract for event producers and hook consumers.
- **Risks/study notes:** Boxed/manual refcount object (not `GObject`) requires consistent `ref/unref` discipline.

### [sources/multimedia/wireplumber/lib/wp/factory.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/factory.c)
- **Purpose:** `WpFactory` wrapper around PipeWire factory globals.
- **Key symbols/config:** mixin-driven feature activation/bind/info event handling.
- **Dependencies:** global-proxy base, pw-object mixin, PipeWire factory events.
- **Integration role:** Represents registry factory objects for object managers/policy.
- **Risks/study notes:** Thin wrapper; behavior mostly inherited from mixin and base proxy classes.

### [sources/multimedia/wireplumber/lib/wp/factory.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/factory.h)
- **Purpose:** Public `WpFactory` type declaration.
- **Key symbols/config:** `WP_TYPE_FACTORY`.
- **Dependencies:** `global-proxy.h`.
- **Integration role:** Type exposure for querying/casting in managers.
- **Risks/study notes:** Header author email string appears typoed; no runtime effect.

### [sources/multimedia/wireplumber/lib/wp/global-proxy.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/global-proxy.c)
- **Purpose:** Base class for PipeWire registry-backed proxies with bind/create/destroy semantics.
- **Key symbols/config:** properties `global`, `factory-name`, `global-properties`, activation `STEP_BIND`, `wp_global_proxy_bind()`, `wp_global_proxy_request_destroy()`.
- **Dependencies:** core/registry internals, proxy base, PipeWire create/bind/destroy APIs.
- **Integration role:** Shared lifecycle logic used by nodes/devices/links/clients/factories.
- **Risks/study notes:** Correctness depends on `WpGlobal` backreference invariants to mitigate registry-bind races; careful ownership flag cleanup on destroy path.

### [sources/multimedia/wireplumber/lib/wp/global-proxy.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/global-proxy.h)
- **Purpose:** Public base class API for registry proxies.
- **Key symbols/config:** destroy request, permission/global-properties getters, explicit bind API.
- **Dependencies:** `proxy.h`, `properties.h`.
- **Integration role:** Common surface for all global-object wrappers.
- **Risks/study notes:** `bind` requires valid underlying `WpGlobal`; failure modes are common during registry churn.

### [sources/multimedia/wireplumber/lib/wp/iterator.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/iterator.c)
- **Purpose:** Generic boxed iterator framework with pluggable methods and helpers for pointer arrays.
- **Key symbols/config:** `WpIterator`, `wp_iterator_new`, `next/reset/fold/foreach`, `wp_iterator_new_ptr_array`.
- **Dependencies:** GLib boxed types/values, `g_rc_box`, SPA `SPA_MEMBER`.
- **Integration role:** Shared iteration primitive across config, events, hooks, object collections.
- **Risks/study notes:** `wp_iterator_new_ptr_array` skips `NULL` entries; item-type detection controls value setter behavior and must match array contents.

### [sources/multimedia/wireplumber/lib/wp/iterator.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/iterator.h)
- **Purpose:** Public iterator API and method table contract.
- **Key symbols/config:** `WpIteratorMethods`, `WP_ITERATOR_METHODS_VERSION`, fold/foreach function typedefs.
- **Dependencies:** `gio/gio.h`, `defs.h`.
- **Integration role:** ABI for custom iterator implementations and generic consumers.
- **Risks/study notes:** Method-table versioning allows future expansion; implementations must populate required callbacks.

### [sources/multimedia/wireplumber/lib/wp/json-utils.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/json-utils.c)
- **Purpose:** Rule matching against properties and JSON container merge helpers.
- **Key symbols/config:** `wp_json_utils_match_rules`, `wp_json_utils_match_rules_update_properties`, `wp_json_utils_merge_containers`.
- **Dependencies:** PipeWire `pw_conf_match_rules`, SPA error strings, SPA JSON builders/iterators.
- **Integration role:** Used by policy/config logic for rule-driven property mutation and section merge behavior.
- **Risks/study notes:** Merge semantics honor `override.` prefix and recursive object merge; incompatible container types return `NULL` and must be handled upstream.

### [sources/multimedia/wireplumber/lib/wp/json-utils.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/json-utils.h)
- **Purpose:** Public declarations for rule-match and merge helpers.
- **Key symbols/config:** `WpRuleMatchCallback`, three utility APIs.
- **Dependencies:** `spa-json.h`, `properties.h`.
- **Integration role:** Stable surface for modules implementing match-action behaviors.
- **Risks/study notes:** Callback-driven error propagation decides whether matching aborts.

### [sources/multimedia/wireplumber/lib/wp/link.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/link.c)
- **Purpose:** `WpLink` wrapper around `pw_link`, with state exposure and linked-object ID accessors.
- **Key symbols/config:** `state` property, `state-changed` signal, `wp_link_new_from_factory`, `wp_link_get_linked_object_ids`, `wp_link_get_state`.
- **Dependencies:** global-proxy base, pw-object mixin, PipeWire link events.
- **Integration role:** Represents graph connections and state transitions for policy/inspection.
- **Risks/study notes:** `wp_link_get_state` requires INFO feature active; callers must activate first or expect guard failures.

### [sources/multimedia/wireplumber/lib/wp/link.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/link.h)
- **Purpose:** Public `WpLink` type, state enum, and utility APIs.
- **Key symbols/config:** `WpLinkState`, constructor-from-factory, linked-object/state getters.
- **Dependencies:** `global-proxy.h`.
- **Integration role:** Consumer-facing API for link introspection/control.
- **Risks/study notes:** Enum mirrors PipeWire states; error text from `wp_link_get_state` is borrowed from underlying info.

