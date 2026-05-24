# Research: sources/multimedia/wireplumber/modules/module-lua-scripting/meson.build

Source group: `group-026364-fb10ee6a539c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/modules/module-lua-scripting/meson.build`
- **Purpose**: Build entrypoint for the `module-lua-scripting` subtree.
- **Important symbols/config**:
  - `wplua_include_dir = include_directories('.')` exposes local headers to subdirs.
  - `subdir('wplua')`, `subdir('api')` delegate actual build logic to child Meson files.
- **Dependencies**: Meson build system; downstream subdir build definitions.
- **Integration role**: Minimal top-level glue that wires Lua runtime and API build pieces together.
- **Risks**: If subdir names/layout change, this file silently becomes stale and module won’t build.
- **Study notes**: Real build targets/flags are not here; inspect `wplua/meson.build` and `api/meson.build` for linkage/runtime details.

### `sources/multimedia/wireplumber/modules/module-lua-scripting/module.c`
- **Purpose**: Implements the exported WirePlumber plugin `lua-scripting`, including a `WpComponentLoader` for `script/lua`.
- **Important symbols/config**:
  - `WpLuaScriptingPlugin` holds shared `lua_State *L` and loaded script handles (`GPtrArray *scripts`).
  - Package loading path:
    - `wp_lua_scripting_package_searcher()` finds `scripts/lib/<name>.lua` via `wp_base_dirs_find_file`.
    - `wp_lua_scripting_package_loader()` executes loaded chunk inside sandbox.
    - `wp_lua_scripting_enable_package_searcher()` injects searcher at `package.searchers[2]`.
  - Lifecycle:
    - `wp_lua_scripting_plugin_enable()` creates Lua engine (`wplua_new`), registers core in registry, enables API + sandbox.
    - `wp_lua_scripting_plugin_disable()` deactivates all script plugins before unref’ing Lua state.
  - Component loader:
    - `supports_type()` only accepts `"script/lua"`.
    - `load()` resolves script path, instantiates `WP_TYPE_LUA_SCRIPT`, returns via `GTask`.
    - `find_script()` behavior depends on `wireplumber.daemon` property and absolute path checks.
  - Entry symbol: `wireplumber__module_init()`.
- **Dependencies**:
  - WirePlumber core/plugin/object framework (`wp/wp.h`), Lua bridge (`wplua`), GLib/GObject async (`GTask`), PipeWire keys.
- **Integration role**: Central broker between WirePlumber component loading and per-script plugin execution (`WpLuaScript` in `script.c`).
- **Risks**:
  - Shared Lua state across scripts means script isolation relies on sandbox correctness.
  - `find_script()` daemon/non-daemon path policy affects security and deployment behavior.
  - `scripts` array growth/lifetime must stay aligned with component unload semantics (no explicit removal here).
- **Study notes**:
  - Track where `wp_lua_scripting_api_init()` is defined to understand Lua-exposed host API surface.
  - Verify expected cleanup path when script components are unloaded individually.

### `sources/multimedia/wireplumber/modules/module-lua-scripting/script.c`
- **Purpose**: Defines `WpLuaScript`, a `WpPlugin` wrapper for one Lua script with activation semantics and sandboxed execution environment.
- **Important symbols/config**:
  - `WpLuaScript` fields: shared `lua_State *L`, script `filename`, optional `WpSpaJson *args`.
  - Properties (`CONSTRUCT_ONLY`, writable):
    - `"lua-engine"` (`PROP_LUA_ENGINE`)
    - `"filename"` (`PROP_FILENAME`)
    - `"arguments"` (`PROP_ARGUMENTS`)
  - Lua-side activation API (`Script` table):
    - `finish_activation()` marks plugin enabled.
    - `finish_activation_with_error(msg)` fails pending transition.
  - Sandbox executor `wp_lua_script_sandbox()`:
    - builds per-script env via `create_sandbox_env`;
    - injects `Script.__self` and `Script.__transition`;
    - stores env in `LUA_REGISTRYINDEX[self]`;
    - sets `_ENV` upvalue for loaded chunk and executes.
  - Enable flow `wp_lua_script_enable()`:
    - loads Lua file, passes optional args, executes with protected call;
    - supports sync or async activation via `Script.async_activation`.
  - Cleanup:
    - `wp_lua_script_cleanup()` removes registry env (`LUA_REGISTRYINDEX[self] = nil`);
    - disable/finalize call cleanup and unref engine/resources.
- **Dependencies**:
  - WirePlumber plugin/transition APIs, `wplua` helpers (`wplua_load_path`, `wplua_pcall`, boxed marshalling), Lua C API, GLib object model.
- **Integration role**: Execution unit created by `module.c`; bridges Lua script lifecycle to WirePlumber feature activation transitions.
- **Risks**:
  - Uses `lightuserdata` identity (`self`, `transition`) in Lua tables; misuse in script land could corrupt flow.
  - Async activation correctness depends on script setting `Script.async_activation` and eventually calling finish methods.
  - Error paths must restore Lua stack (`lua_settop`) consistently; regressions here can poison shared engine state.
- **Study notes**:
  - Review Lua script conventions expected by this host (`Script.async_activation`, call patterns).
  - Check thread/context assumptions of transition callbacks and Lua state usage.

### `sources/multimedia/wireplumber/modules/module-lua-scripting/script.h`
- **Purpose**: Public type declaration for the per-script plugin object.
- **Important symbols/config**:
  - `WP_TYPE_LUA_SCRIPT`
  - `G_DECLARE_FINAL_TYPE (WpLuaScript, ..., WpPlugin)`
- **Dependencies**: `wp/wp.h`, `wplua/wplua.h`, GObject type system.
- **Integration role**: Shared interface boundary used by `module.c` to instantiate Lua script plugins.
- **Risks**: Minimal; mostly type plumbing. ABI stability matters if consumed outside module internals.
- **Study notes**: Behavior is entirely in `script.c`; header intentionally keeps surface small.

