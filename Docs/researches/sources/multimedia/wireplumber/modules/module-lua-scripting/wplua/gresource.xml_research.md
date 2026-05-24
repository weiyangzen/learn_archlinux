# Research: sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/gresource.xml

Source group: `group-026366-57e26ff9e3ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/boxed.c`
- Purpose: Implements Lua userdata behavior for `G_TYPE_BOXED` values (`GBoxed` metatable), including method lookup, property-like access for `WpProperties`, assignment, iteration, and type checks.
- Important symbols/configuration: `_wplua_gboxed___index`, `_wplua_gboxed___newindex`, `_wplua_gboxed___pairs`, `wplua_pushboxed`, `wplua_toboxed`, `wplua_checkboxed`, registry key `wplua_vtables`, special-case `WP_TYPE_PROPERTIES`.
- Dependencies: Lua C API, GLib `GValue`/`GType`, WirePlumber `WpProperties`, `WpIterator`.
- Integration role: Core boxed-object bridge used by higher-level bindings and by registry-provided per-type method tables.
- Risks: `__index` returns `0` when missing key (Lua gets `nil`, silent failure); `__newindex` stringifies userdata pointers for properties (possible accidental pointer leakage/unstable values); behavior is heavily special-cased for `WP_TYPE_PROPERTIES`.
- Study notes: Track ownership flow (`g_value_dup_boxed` + `ensure_unique_owner` + `g_value_take_boxed`) and how boxed methods are inherited through GType parent traversal.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/closure.c`
- Purpose: Converts Lua functions to `GClosure` and safely invalidates them when Lua state shuts down.
- Important symbols/configuration: `WpLuaClosureStore` in Lua registry (`wplua_closures`), `_wplua_closure_marshal`, `_wplua_closure_invalidate`, `_wplua_closure_finalize`, `wplua_function_to_closure`.
- Dependencies: GLib closures/refcounted boxes, Lua registry references, value conversion helpers.
- Integration role: Enables GObject signal callbacks implemented in Lua while preventing post-shutdown callback into dead `lua_State`.
- Risks: `static int reentrant` is process-global and not per-state/thread; GC stop/collect/restart strategy may add runtime overhead or subtle reentrancy behavior.
- Study notes: Lifecycle is key: Lua ref (`func_ref`) + weak tracking array + invalidate/finalize notifiers form the safety net.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/gresource.xml`
- Purpose: Declares embedded Lua resource(s) for runtime loading via GResource.
- Important symbols/configuration: Prefix `/org/freedesktop/pipewire/wireplumber/wplua/`; includes compressed `sandbox.lua`.
- Dependencies: GLib resource system (`glib-compile-resources`/Meson integration).
- Integration role: Supports `resource:///.../sandbox.lua` URI in runtime sandbox enabling.
- Risks: Resource path drift breaks sandbox loading at runtime.
- Study notes: Verify URI constant in `wplua.c` matches this prefix and filename exactly.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/meson.build`
- Purpose: Builds the `wplua` static library and its embedded resources; exports dependency object for other modules.
- Important symbols/configuration: `wplua_lib_sources`, `gnome.compile_resources(..., c_name: '_wplua', extra_args: '--manual-register')`, `wplua_lib`, `wplua_dep`.
- Dependencies: Meson, GNOME resource tooling, `wp_dep`, `lua_dep`.
- Integration role: Packaging boundary for all Lua bridge components and resource registration symbol (`_wplua_register_resource`).
- Risks: Missing source/resource entries lead to link/runtime failures; manual resource registration requires explicit call in code.
- Study notes: Keep source list and public headers synchronized when extending API.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/object.c`
- Purpose: Implements Lua userdata behavior for GObjects (`GObject` metatable), including property access, method lookup, signal connection, and action-signal emission.
- Important symbols/configuration: `_wplua_gobject_call`, `_wplua_gobject_connect`, `_wplua_gobject___index`, `_wplua_gobject___newindex`, `wplua_pushobject`, `wplua_checkobject`, registry key `wplua_vtables`.
- Dependencies: GObject signal/property APIs, Lua C API, closure bridge (`wplua_function_to_closure`), value conversion helpers.
- Integration role: Main object interop layer exposing native WirePlumber/GObject APIs to Lua scripts.
- Risks: `_wplua_gobject_call` checks only “not enough args”; if too many args are passed, loop uses `query.param_types[i]` past declared signal params (out-of-bounds read risk). Property lookup/method naming collisions can change script behavior.
- Study notes: Read with GLib signal semantics in mind (`G_SIGNAL_ACTION` guard is intentional policy).

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/private.h`
- Purpose: Internal declarations shared by wplua C units.
- Important symbols/configuration: log topic declaration, init hooks (`_wplua_init_*`), userdata internals, `_wplua_pcall`.
- Dependencies: Public `wplua.h`, GLib declarations/macros.
- Integration role: Defines non-public internal contract between implementation files.
- Risks: Signature drift between declarations and definitions can silently break behavior across units.
- Study notes: Use this as the map of internal extension points when tracing call paths.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/sandbox.lua`
- Purpose: Builds restricted Lua execution environment and provides `sandbox(chunk, ...)` wrapper with optional per-chunk isolation.
- Important symbols/configuration: `SANDBOX_CONFIG.isolate_env`, `SANDBOX_ENV`, optional `SANDBOX_EXPORT`, protected table wrappers (`__newindex` errors), `SANDBOX_ENV_LIST` retention in isolate mode.
- Dependencies: Lua base libs plus `debug.setupvalue`; expects selected globals in `_G`.
- Integration role: Security/control layer applied by `wplua_enable_sandbox()` before running external scripts.
- Risks: Includes `debug` and `require`, which may expand attack surface depending on host-provided globals/modules; isolate mode keeps environments alive intentionally (memory growth over many chunks).
- Study notes: Distinguish “common_env” vs “isolate_env” for state-sharing and GC behavior.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/userdata.c`
- Purpose: Low-level `GValue` userdata allocation, metatable binding, type validation, GC, and equality support.
- Important symbols/configuration: `_wplua_pushgvalue_userdata`, `_wplua_togvalue_userdata_named`, `_wplua_get_metatable_name`, `_wplua_gvalue_userdata___gc`, `_wplua_gvalue_userdata___eq_impl`.
- Dependencies: Lua userdata/metatable APIs, GLib `GValue`/`GType`.
- Integration role: Foundational utility used by both object and boxed layers.
- Risks: Hard `g_error()` on malformed userdata length/type can terminate process if debug APIs are abused; equality compares underlying pointer identity only.
- Study notes: The rawlen check (`sizeof(GValue)`) is a deliberate integrity guard for userdata tampering.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/value.c`
- Purpose: Converts between Lua values and GLib types (`WpProperties`, `GVariant`, enums, generic `GValue`).
- Important symbols/configuration: `wplua_table_to_properties`, `wplua_properties_to_table`, `wplua_lua_to_gvariant`, `wplua_gvariant_to_lua`, `wplua_lua_to_gvalue`, `wplua_gvalue_to_lua`.
- Dependencies: Lua type/stack APIs, GLib variants/enums/values, WirePlumber properties and iterators.
- Integration role: Serialization/deserialization core used by signal calls, property accessors, and general binding glue.
- Risks: In `wplua_table_to_properties`, value conversion appears to read `-2` (key) instead of `-1` (value), likely causing key/value corruption; unsupported Lua types degrade silently in some paths (warnings + `NULL`/`nil`).
- Study notes: Review stack index usage carefully; this file is the highest bug-density area due to heavy manual stack manipulation.

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/wplua.c`
- Purpose: Runtime entrypoints for Lua state lifecycle, protected calls, sandbox bootstrapping, method registration, and script loading from buffer/URI/path.
- Important symbols/configuration: `wplua_new/ref/unref`, `_wplua_openlibs`, `_wplua_pcall` with traceback handler, `URI_SANDBOX`, registry keys `wplua_vtables` and `wplua_closures` init path, type-method registration.
- Dependencies: Lua runtime API, GLib/GIO (`GFile`, `GBytes`, URI/path helpers), WirePlumber logging/error domain, compiled resource registration.
- Integration role: Top-level orchestrator for embedding Lua into WirePlumber modules.
- Risks: `wplua_ref/unref` refcount in Lua extraspace assumes disciplined ownership; `_wplua_load_buffer` shebang stripping assumes newline exists; permissive library set includes `debug`/`os` unless sandbox further constrains usage.
- Study notes: Understand distinction between `_wplua_pcall` (internal int status) and `wplua_pcall` (GError wrapper).

## FILE: `sources/multimedia/wireplumber/modules/module-lua-scripting/wplua/wplua.h`
- Purpose: Public API for the Lua bridge layer.
- Important symbols/configuration: error domain (`WP_DOMAIN_LUA`), `WpLuaError`, sandbox flags, lifecycle APIs, conversion APIs, loader APIs, `G_DEFINE_AUTOPTR_CLEANUP_FUNC(lua_State, wplua_unref)`.
- Dependencies: WirePlumber core headers, Lua headers, GLib types/macros.
- Integration role: Contract consumed by other WirePlumber components embedding/exposing Lua functionality.
- Risks: API consumers must follow transfer annotations (`push -> transfer full`, etc.) to avoid leaks/UAF; no compile-time enforcement.
- Study notes: Use this header as the authoritative ownership and call-surface reference before diving into internals.

