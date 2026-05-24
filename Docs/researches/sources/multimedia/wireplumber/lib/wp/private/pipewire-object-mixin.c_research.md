# Research: sources/multimedia/wireplumber/lib/wp/private/pipewire-object-mixin.c

Source group: `group-026362-aedc5c5e0de7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/wireplumber/lib/wp/private/internal-comp-loader.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/private/internal-comp-loader.c)
- **Purpose:** Implements WirePlumber’s internal component loader for multiple component types (`module`, `pw-module`, `built-in`, `profile`, `array`, etc.), including profile expansion, dependency resolution, ordering, and async loading.
- **Important symbols/configuration:** `ComponentData`, `FeatureState`, `parse_components()`, `add_component()` (DFS dependency walk), `sort_components_before_after()` (ordering + cycle detection), `parse_profile_description()` (recursive profile inheritance), `wp_internal_comp_loader_load()` (main dispatcher), built-ins (`ensure-no-media-session`, `export-core`, `settings-instance`).
- **Dependencies:** GLib/GObject (`GTask`, `GPtrArray`, `GHashTable`, refcounting), WirePlumber core/transition/json/properties APIs, PipeWire (`pw_context_load_module`, registry/object manager primitives), dynamic modules via `GModule`.
- **Integration role:** Core bridge between static config (`wireplumber.profiles`, `wireplumber.components`, rules) and runtime component activation; enforces load order and feature gating before calling `wp_core_load_component()`.
- **Risks:** 
  - Duplicate `provides` keys overwrite previous entries in `feat_components`.
  - Optional dependencies in `wants` are treated strictly (missing provider is an error).
  - Dependency sorting assumes consistent `provides` naming and can hard-fail on circular `before/after`.
  - Asynchronous failure behavior differs by required/optional/strongly-required chain; operational behavior can be surprising without tracing.
- **Study notes:** Trace `STEP_PARSE -> STEP_GET_NEXT -> STEP_LOAD_NEXT`; focus on how `required_by` propagates “strong requirement” through optional components and how rules merge/override JSON containers.

### [sources/multimedia/wireplumber/lib/wp/private/internal-comp-loader.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/private/internal-comp-loader.h)
- **Purpose:** Public-private declaration for `WpInternalCompLoader` type.
- **Important symbols/configuration:** `WP_TYPE_INTERNAL_COMP_LOADER`, `G_DECLARE_FINAL_TYPE(...)`.
- **Dependencies:** `component-loader.h`, GObject type system.
- **Integration role:** Lets the internal loader participate as a `WpComponentLoader` implementation.
- **Risks:** Minimal; no behavior, only type declaration.
- **Study notes:** Pair with `.c` for actual interface vfunc wiring.

### [sources/multimedia/wireplumber/lib/wp/private/parse-conf-section.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/private/parse-conf-section.c)
- **Purpose:** Temporary local copy of PipeWire config-section parsing logic for `context.spa-libs` and `context.modules`.
- **Important symbols/configuration:** `parse_spa_libs()`, `parse_modules()`, `load_module()`, `_pw_context_parse_conf_section()`.
- **Dependencies:** SPA JSON/utils, PipeWire context/config APIs (`pw_conf_section_for_each`, `pw_context_load_module`, `pw_context_add_spa_lib`).
- **Integration role:** Compatibility shim until upstream `pw_context_parse_conf_section()` behavior is fixed.
- **Risks:** 
  - Divergence from upstream PipeWire behavior over time.
  - `have_match` is always `true` in shown code path, so condition filtering appears effectively inactive here.
  - Module load semantics rely on string flags parsing (`ifexists`, `nofail`), easy to misconfigure.
- **Study notes:** Compare against current upstream `conf.c` when updating WirePlumber’s vendored logic.

### [sources/multimedia/wireplumber/lib/wp/private/permission-manager.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/private/permission-manager.h)
- **Purpose:** Declares client add/remove hooks for a private permission manager.
- **Important symbols/configuration:** Opaque `WpPermissionManager`; `wp_permission_manager_add_client()`, `wp_permission_manager_remove_client()`.
- **Dependencies:** `client.h` (`WpClient`).
- **Integration role:** Entry points for client lifecycle integration with permission policy logic (implementation not shown).
- **Risks:** Interface-only view; behavior, ownership, and thread assumptions are unknown without corresponding `.c`.
- **Study notes:** Locate implementation to confirm permission propagation timing and cleanup guarantees.

### [sources/multimedia/wireplumber/lib/wp/private/pipewire-object-mixin.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/private/pipewire-object-mixin.c)
- **Purpose:** Shared mixin implementation for PipeWire-backed objects: info/properties exposure, param enumeration/set, param caching, event handling, and impl-side method forwarding.
- **Important symbols/configuration:** `WpPwObjectMixinPriv` interface, `WpPwObjectMixinData`, param store (`wp_pw_object_mixin_store_param()`), async enum flow (`wp_pw_object_mixin_enum_params_unchecked()` + sync barrier), feature activation hooks (`wp_pw_object_mixin_activate_get_next_step()`, `wp_pw_object_mixin_cache_params()`), proxy lifecycle handlers.
- **Dependencies:** WirePlumber object/proxy/core/spa helpers, SPA/pipewire param/info structures, GLib tasks/signals/qdata.
- **Integration role:** Core abstraction layer used by multiple proxy/impl classes to avoid duplicated PipeWire parameter/info plumbing.
- **Risks:** 
  - Task lifecycle is complex; race handling relies on list bookkeeping and proxy-destroy cancellation paths.
  - `subscribe_params` stores duplicate IDs (`FIXME` noted), potentially redundant notifications/work.
  - Correctness depends on interface-provided offsets/masks; wrong class setup can corrupt reads.
- **Study notes:** Understand three planes separately: external `WpPipewireObject` API, proxy event ingestion, and impl event emission; then map where feature flags gate cache behavior.

### [sources/multimedia/wireplumber/lib/wp/private/pipewire-object-mixin.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/private/pipewire-object-mixin.h)
- **Purpose:** Declares mixin interface/data/contracts used by PipeWire object classes.
- **Important symbols/configuration:** activation step enums, property enums, `WpPwObjectMixinPrivInterface` function table, info-init macros (`..._info_init` / `_no_params`), param-store flags (`APPEND`, `CLEAR`, `REMOVE`, etc.), helper API for event/method glue.
- **Dependencies:** `proxy-interfaces.h`, PipeWire headers/types.
- **Integration role:** Contract that concrete objects implement/fill so shared mixin code can operate generically across PW object kinds.
- **Risks:** Macro-heavy setup is powerful but brittle; incorrect offsets or masks lead to subtle runtime bugs.
- **Study notes:** Start from `WpPwObjectMixinPrivInterface` fields, then follow required callbacks used in `.c` (`update_info`, `emit_info`, `enum_params[_sync]`, `set_param`).

### [sources/multimedia/wireplumber/lib/wp/private/registry.c](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/private/registry.c)
- **Purpose:** Implements WirePlumber object registry lifecycle for PipeWire globals, proxy-owned globals, and local WP objects; coordinates object managers.
- **Important symbols/configuration:** `registry_global()` / `registry_global_remove()`, `wp_registry_prepare_new_global()`, deferred exposure via `tmp_globals` + `expose_tmp_globals()`, object-manager notifications, `wp_global_rm_flag()` semantics for `APPEARS_ON_REGISTRY` and `OWNED_BY_PROXY`.
- **Dependencies:** PipeWire registry/proxy APIs, WirePlumber `WpGlobalProxy`, `WpObjectManager`, `WpCore` idle/sync behavior, GLib arrays/refcount helpers.
- **Integration role:** Central consistency point between incoming PipeWire registry events and higher-level object-manager consumers; handles event-order races around bind/global timing.
- **Risks:** 
  - State machine around flags/proxy ownership is subtle; incorrect flag transitions can leak or prematurely destroy proxies/globals.
  - Relies on deferred exposure timing assumptions within sync cycle.
  - Globals array can have gaps and invalidated IDs (`SPA_ID_INVALID`), requiring careful checks in consumers.
- **Study notes:** Read `wp_registry_prepare_new_global()` + `expose_tmp_globals()` + `wp_global_rm_flag()` as one unit; most lifecycle invariants live there.

### [sources/multimedia/wireplumber/lib/wp/private/registry.h](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/lib/wp/private/registry.h)
- **Purpose:** Declares internal registry/global data structures and lifecycle APIs.
- **Important symbols/configuration:** `struct _WpRegistry` fields (`globals`, `tmp_globals`, `objects`, `object_managers`, `features`), `WpGlobalFlags`, `struct _WpGlobal`, inline ref/unref helpers and `wp_registry_mark_feature_provided()`.
- **Dependencies:** `core.h`, `global-proxy.h`, PipeWire types.
- **Integration role:** Shared internal contract for registry management across core/private components.
- **Risks:** Header reveals mutable internals directly; misuse by callers could violate invariants expected by `registry.c`.
- **Study notes:** Keep `flags/id/proxy/registry` invariants in sync with `wp_global_rm_flag()` behavior when auditing related code.

