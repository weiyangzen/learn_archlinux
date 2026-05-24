# Research: sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_object_interest_api.rst

Source group: `group-026355-6b9d83345668`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_core_api.rst`
- **Purpose:** Documents Lua-exposed static `Core` helpers for WirePlumber runtime interactions when direct `WpCore` object access is hidden.
- **Important symbols/config:**
  - Introspection: `Core.get_properties()`, `Core.get_info()`.
  - Event loop scheduling: `Core.idle_add()`, `Core.timeout_add()`, `GSource.destroy()`.
  - Sync/lifecycle: `Core.sync()`, `Core.quit()`.
  - API plugin loading: `Core.require_api(...)`.
  - Feature probing: `Core.test_feature(feature)`.
- **Dependencies:** Binds to `wp_core_*` C APIs and GLib source lifecycle (`g_source_destroy`); depends on plugin naming convention `*-api`.
- **Integration role:** Core orchestration entrypoint for script timing, capability checks, and lazy API plugin acquisition (notably in `wpexec` flows).
- **Risks:** `Core.quit()` / `Core.require_api()` no-op in daemon context; callback return semantics (`true` repeats, `false` removes) can cause accidental endless timers.
- **Study notes:** Pair with `lua_gobject.rst` for callback/type-marshalling expectations and with plugin docs for action signals.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_gobject.rst`
- **Purpose:** Defines the Lua↔GObject interoperability model used by most WirePlumber Lua objects.
- **Important symbols/config:**
  - Property access via `obj["prop"]` read/write.
  - Signals: `GObject.connect(self, detailed_signal, callback)`.
  - Action signals as dynamic methods: `GObject.call(self, action_signal, ...)`.
  - Conversion tables: C↔Lua and Lua↔`GVariant`.
  - Closure and reference-counting behavior.
- **Dependencies:** GNOME GObject fundamentals (properties/signals), GType registration, WirePlumber wrappers, GLib variants.
- **Integration role:** Foundational semantics for every other Lua API page (ObjectManager, proxies, Core plugin calls, constraints typing).
- **Risks:** Strong-reference closure cycles can leak objects; Lua table→`GVariant` conversion loses array-vs-dict distinction (all tables become vardict); enum nickname mismatches can break calls.
- **Study notes:** This file is the primary correctness guide for callback signatures and type expectations across all Lua API usage.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_introduction.rst`
- **Purpose:** Entry overview of Lua runtime in WirePlumber, version support, sandbox constraints, and method-call conventions.
- **Important symbols/config:**
  - Lua 5.4 primary, 5.3 compatibility.
  - Sandbox restrictions: script isolation, immutable API tables, restricted stdlib (`io.*`, `os.exit` unavailable), required `object:method(...)` syntax.
  - Reference to exposed API list via `literalinclude` from `sandbox.lua` lines 27–30.
- **Dependencies:** `wpexec` tool, internal `sandbox.lua`, Lua language manual.
- **Integration role:** Defines execution/security boundaries for all scripting docs.
- **Risks:** Users may assume full Lua stdlib/process APIs; static line-based include can drift if source file changes.
- **Study notes:** Validate sandbox-exported symbols from referenced source when auditing script portability.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_local_module_api.rst`
- **Purpose:** Documents `LocalModule` constructor for loading PipeWire modules inside WirePlumber process.
- **Important symbols/config:**
  - `LocalModule(name, arguments, properties)`.
  - Lifecycle tied to Lua references (last reference dropped => unload).
  - `properties` converted through Lua→`WpProperties` rules.
- **Dependencies:** `WpImplModule` binding, Lua conversion rules in `lua_gobject.rst`.
- **Integration role:** Script-level dynamic module management hook.
- **Risks:** Reference retention can keep modules loaded unintentionally; malformed property tables may fail conversion.
- **Study notes:** Check ownership patterns and garbage-collection timing in long-running scripts.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_log_api.rst`
- **Purpose:** Logging/debug API for scripts.
- **Important symbols/config:**
  - Constructor: `Log.open_topic(topic)` (script topics should be `s-*`).
  - Methods: `warning`, `notice`, `info`, `debug`, `trace`.
  - Utility: `Debug.dump_table(t)`.
- **Dependencies:** WirePlumber logging macros (`wp_*_object`), topic taxonomy in daemon logging docs.
- **Integration role:** Standard observability surface for script behavior and troubleshooting.
- **Risks:** Mis-topic usage reduces log filtering quality; `dump_table` recursion/noise risk on large structures.
- **Study notes:** Useful with `Core.require_api` examples when inspecting returned tables/GVariant conversions.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_object_api.rst`
- **Purpose:** Placeholder page for `WpObject` Lua API.
- **Important symbols/config:** Only title/anchor present; no methods documented here.
- **Dependencies:** Implied dependency on broader `WpObject` docs not included in this file.
- **Integration role:** TOC anchor/stub.
- **Risks:** Readers may expect API details and miss behavior unless they follow other pages.
- **Study notes:** Track whether content moved elsewhere or this is an unfinished doc node.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_object_interest_api.rst`
- **Purpose:** Defines `Interest`/`Constraint` DSL for object filtering and matching.
- **Important symbols/config:**
  - `Interest { type = "...", Constraint {...}, ... }`.
  - Constraint tuple order is strict: subject, verb, object (when required).
  - Verb aliases (`equals`/`=`, `matches`/`#`, etc.).
  - Constraint `type` field (`pw-global`, `pw`, `gobject`).
  - `Interest.matches(self, obj)`.
- **Dependencies:** `WpObjectInterest`, `WpConstraintVerb`, `WpConstraintType`, Lua type conversion behavior.
- **Integration role:** Core filter language used heavily by ObjectManager and node/port lookup APIs.
- **Risks:** Wrong tuple order or wrong constraint type silently changes match scope; string-vs-integer typing for property comparisons may affect results.
- **Study notes:** Keep examples for `in-list`/`in-range` handy; verify property namespace (`pw-global` vs `pw`) during debugging.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_object_manager_api.rst`
- **Purpose:** Documents `ObjectManager` for tracking objects matching one or more interests.
- **Important symbols/config:**
  - Constructor: `ObjectManager(interest_list)`.
  - Activation: `activate()`.
  - Querying: `get_n_objects()`, `iterate(interest)`, `lookup(interest)`.
  - OR semantics across provided interests.
- **Dependencies:** `WpObjectManager`, `Interest` API.
- **Integration role:** Primary discovery/cache mechanism for dynamic PipeWire/WirePlumber objects.
- **Risks:** Missing `activate()` yields empty behavior; broad interests can over-collect and increase callback churn.
- **Study notes:** Initial activation emits additions for pre-existing matches; code should tolerate startup bursts.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_proxies_api.rst`
- **Purpose:** Aggregates Lua methods across proxy-related bindings (`WpProxy` and derived types).
- **Important symbols/config:**
  - Generic proxy: `Proxy.get_interface_type()`.
  - Pipewire object params: `iterate_params`, `set_param`.
  - Node/Port inspection/control: `Node.get_state`, port counters/lookups, `send_command`, `Port.get_direction`.
  - Client permissions: `update_permissions`, `attach_permission_manager`, `get_permission_manager`.
  - Metadata: `Metadata.iterate`, `Metadata.find`.
  - Permission manager lifecycle/rules API (`set_*_permissions`, `add_*_match`, `remove_match`, `update_permissions`).
- **Dependencies:** Numerous `wp_*` C bindings; `Interest`; permission bit constants (`Perm.*` referenced by example).
- **Integration role:** Operational control plane for runtime objects, params, metadata, and access control.
- **Risks:** Permission misconfiguration can overgrant/lock out clients; `set_param` with invalid pod/param names can fail at runtime; methods added `since 0.4.2` require version awareness.
- **Study notes:** This is the densest practical API page; map each method to object type before scripting to avoid wrong-method assumptions.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_session_item_api.rst`
- **Purpose:** Session item lifecycle/configuration methods.
- **Important symbols/config:**
  - Association lookup: `get_associated_proxy(type)`.
  - Lifecycle: `reset()`, `register()`, `remove()`.
  - Config: `configure(properties)` returning boolean.
- **Dependencies:** `WpSessionItem` binding and property-table conversion behavior.
- **Integration role:** Script hooks for creating/configuring/removing session graph elements.
- **Risks:** Ignoring `configure()` false return can hide failed setup; unregister/remove ordering issues possible in consumer scripts.
- **Study notes:** Pair with object/proxy docs to understand expected associated proxy types.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_spa_device_api.rst`
- **Purpose:** Managed-object storage/lookup helpers on SPA devices.
- **Important symbols/config:**
  - `SpaDevice.get_managed_object(id)`.
  - `SpaDevice.store_managed_object(id, object|nil)`.
- **Dependencies:** `WpSpaDevice` binding, generic GObject storage semantics.
- **Integration role:** Attaches arbitrary managed objects by integer ID to device context.
- **Risks:** ID collisions or stale object retention can create hidden state bugs.
- **Study notes:** Clarify ownership/lifetime expectations in implementation code when using stored objects.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/lua_spa_pod.rst`
- **Purpose:** Placeholder for Spa Pod Lua docs.
- **Important symbols/config:** Title/anchor only; no API details here.
- **Dependencies:** Implied relation to pod usage in `PipewireObject.set_param` / param iteration.
- **Integration role:** Stub TOC node.
- **Risks:** Missing documentation for a key data structure can force source-level investigation.
- **Study notes:** Follow references from proxy param APIs for real pod construction/manipulation guidance.

## `sources/multimedia/wireplumber/docs/rst/scripting/lua_api/meson.build`
- **Purpose:** Registers Lua API `.rst` files into Sphinx build inputs.
- **Important symbols/config:**
  - `sphinx_files += files(...)` explicit list of 12 Lua API pages.
  - Comment warns to also add files to TOC directory.
- **Dependencies:** Meson build system and Sphinx doc pipeline.
- **Integration role:** Doc build wiring; missing entries here exclude pages from generated docs.
- **Risks:** Drift between filesystem docs and `sphinx_files`/TOC causes undocumented or unbuilt pages.
- **Study notes:** Any new Lua API page requires synchronized updates in both this list and TOC structure.

