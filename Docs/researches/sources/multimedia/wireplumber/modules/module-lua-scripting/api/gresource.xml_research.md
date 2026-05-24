# Research: sources/multimedia/wireplumber/modules/module-lua-scripting/api/gresource.xml

Source group: `group-026365-dbe4ec088d8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/modules/module-lua-scripting/api/api.c`
- **Purpose:** Main C bridge that exposes WirePlumber/GLib/PipeWire functionality to Lua and registers all Lua-visible globals/type methods.
- **Important symbols/configuration:**
  - `URI_API` points to embedded `api.lua` resource and is loaded at init.
  - `get_wp_core()` pulls `wireplumber_core` from Lua registry; `get_wp_export_core()` prefers export core.
  - `wp_lua_scripting_api_init()` is the central bootstrap (globals + type method registrations + loading `api.lua`).
  - `core_require_api()` delegates to transition logic from included `require.c`.
- **Dependencies:** GLib (`GSource`, closures, async), WirePlumber core/object APIs, PipeWire permission bits, `wplua` conversion/helpers, gettext.
- **Integration role:** Acts as the runtime ABI between Lua scripts and WirePlumber internals; all high-level Lua API calls eventually map here.
- **Risks:**
  - Very broad surface area; weak argument validation in some paths can crash or `luaL_error` hard-stop scripts.
  - `client_update_permissions()` dereferences `arr` even if permission table is empty (potential null deref).
  - Async callback/closure lifecycle is complex; misuse can cause leaks or invalid callbacks.
  - Table iteration with `lua_next` is order-undefined where callers may assume list semantics.
- **Study notes:** Trace from `wp_lua_scripting_api_init()` to specific method tables; focus on async flows (`core_sync`, `object_activate`, event hooks) and on table-vs-boxed conversion boundaries.

## `sources/multimedia/wireplumber/modules/module-lua-scripting/api/api.lua`
- **Purpose:** Lua-side API facade: validates/normalizes Lua constructs and defines sandbox exports/constants.
- **Important symbols/configuration:**
  - `Constraint(spec)` validates verb/type and sets metatable `__name = "Constraint"` (required by C side interest parser).
  - `SANDBOX_EXPORT` is the curated script-facing API map.
  - Constants: `Id`, `Features`, `Feature`, `Perm`.
  - `WpConf["__new"] = WpConf_new` enables constructor-style use.
- **Dependencies:** Globals injected by `api.c` (`WpCore`, `WpObjectInterest_new`, `WpSpaPod`, etc.).
- **Integration role:** Thin policy/ergonomics layer over raw C exports; normalizes user input before C receives it.
- **Risks:** `pairs()` iteration order is undefined; acceptable for maps, risky if callers treat tables as ordered lists.
- **Study notes:** Verify `Constraint` verb/type mapping against C enum expectations (`object_interest_new_add_constraint`).

## `sources/multimedia/wireplumber/modules/module-lua-scripting/api/gresource.xml`
- **Purpose:** Declares `api.lua` as a compiled GResource.
- **Important symbols/configuration:** Resource prefix `/org/freedesktop/pipewire/wireplumber/m-lua-scripting/`; file compressed.
- **Dependencies:** GLib resource system; Meson resource compilation.
- **Integration role:** Enables `wplua_load_uri()` in `api.c` via `resource:///.../api.lua`.
- **Risks:** Prefix/path mismatch would break Lua API bootstrap at runtime.
- **Study notes:** Keep URI in `api.c` and prefix/file here in lockstep.

## `sources/multimedia/wireplumber/modules/module-lua-scripting/api/json.c`
- **Purpose:** Converts between `WpSpaJson` and Lua values; provides JSON constructors, parsing, merge, type checks.
- **Important symbols/configuration:**
  - `push_luajson()` recursive converter with recursion cap (`n_recursions`).
  - Constructors: `WpSpaJson.Raw/Null/Boolean/Int/Float/String/Array/Object`.
  - Methods: `parse`, `merge`, `to_string`, `is_*`, etc.
- **Dependencies:** WirePlumber SPA JSON + iterators, `wplua` boxed bindings, Lua C API.
- **Integration role:** Shared utility used by settings/conf/rule APIs to move JSON across Lua/C boundary.
- **Risks:**
  - Array/object construction via `lua_next` may not preserve intended order for numeric keys.
  - `merge` only supports container types; errors out otherwise.
- **Study notes:** Check how `parse` output shape is consumed by scripts (especially object/array recursion and string fallback behavior).

## `sources/multimedia/wireplumber/modules/module-lua-scripting/api/meson.build`
- **Purpose:** Build rule compiling `gresource.xml` into C resources.
- **Important symbols/configuration:** `gnome.compile_resources('m-lua-scripting-resources', ..., c_name: '_m_lua_scripting_resources')`.
- **Dependencies:** Meson GNOME module + GLib resource tooling.
- **Integration role:** Produces embedded Lua API payload consumed at runtime.
- **Risks:** Build-time only; failures surface as missing resource symbols or runtime load failures.
- **Study notes:** Resource target name/c symbol should align with module linkage expectations.

## `sources/multimedia/wireplumber/modules/module-lua-scripting/api/pod.c`
- **Purpose:** Bidirectional conversion between Lua values/tables and `WpSpaPod` (PipeWire SPA POD types).
- **Important symbols/configuration:**
  - Primitive conversion table `primitive_lua_types[]` maps SPA type × Lua type to add-functions.
  - Constructors for many pod kinds (`Object`, `Struct`, `Sequence`, `Array`, `Choice.*`, primitives).
  - `push_luapod()` parses PODs back into Lua scalar/table representations.
  - `builder_add_table_inner()` enforces array/choice table schema.
- **Dependencies:** WirePlumber SPA POD builders/parsers, SPA type/id tables, `wplua`, Lua C API.
- **Integration role:** Core data-interop layer for param negotiation/control payloads in Lua scripts.
- **Risks:**
  - Complex coercion rules can silently transform values (`"1"`→bool true, etc.).
  - Some builders rely on table iteration order (`lua_next`) where order may matter.
  - Bytes parsing copies to stack buffer sized by payload; very large blobs can stress stack.
- **Study notes:** Validate caller contracts for table schemas (`Object` fields, `Sequence` controls, `Choice` layout) before extending.

## `sources/multimedia/wireplumber/modules/module-lua-scripting/api/require.c`
- **Purpose:** Implements async transition used by `Core.require_api(...)` to ensure API plugins are loaded before callback execution.
- **Important symbols/configuration:**
  - `WpRequireApiTransition` (`apis`, `pending_plugins`).
  - Step machine: `STEP_LOAD_PLUGINS`.
  - Plugin module naming convention: `"libwireplumber-module-%s"` with `%s` from `"<api>-api"`.
  - `wp_require_api_transition_new_from_lua()` expects N-1 strings + final callback.
- **Dependencies:** WirePlumber transition framework, core component loader, plugin lookup, `wplua` closures.
- **Integration role:** Deferred plugin bootstrap mechanism behind Lua API-level dynamic requirements.
- **Risks:**
  - On transition failure, code logs warning and schedules core disconnect (aggressive failure behavior).
  - Fixed-size `module_name[50]` may truncate very long API names.
  - Tight coupling via `#include "require.c"` inside `api.c` (nonstandard compilation pattern).
- **Study notes:** Follow lifecycle: Lua call → transition creation → async component loads → callback invoked with loaded plugin instances.

