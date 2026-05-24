# Research: sources/multimedia/wireplumber/tests/wplua/meson.build

Source group: `group-026403-4265f2572ef7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/tests/wplua/meson.build`

**Purpose**
Defines the WirePlumber Lua test targets and test runtime environment for this directory.

**Important symbols / configuration**
- `common_deps = [wplua_dep, pipewire_dep, wp_dep]`: shared link deps for all tests here.
- `common_env = common_test_env` plus:
  - `WIREPLUMBER_DATA_DIR = meson.current_source_dir()`
  - `G_TEST_SRCDIR = meson.current_source_dir()`
  - `G_TEST_BUILDDIR = meson.current_build_dir()`
- Test executables:
  - `test-wplua` (from `wplua.c`)
  - `script-tester` (from `../script-tester.c`)
- Lua API script tests run through `script_tester` with args:
  - `pod.lua`, `json.lua`, `json-utils.lua`, `monitor-rules.lua`, `require.lua`, `async-activation.lua`, `settings.lua`, `event-hooks.lua`, `properties.lua`.

**Dependencies**
- Build/runtime coupling to WirePlumber Lua support (`wplua_dep`), PipeWire (`pipewire_dep`), and WirePlumber core (`wp_dep`).
- Script-based tests depend on `script-tester` behavior and on test data layout under this source dir.

**Integration role**
- Connects C-level unit tests (`wplua.c`) and Lua-script API tests into Meson/CTest pipeline.
- Ensures test environment variables point tests to correct source/build paths, reducing path ambiguity.

**Risks**
- Environment-sensitive: wrong `WIREPLUMBER_DATA_DIR`/`G_TEST_*` can cause script lookup failures.
- Shared `script_tester` means a bug there can fail many logically independent Lua tests.
- Adding/renaming Lua test files without updating args can silently reduce coverage if not tracked.

**Study notes**
- Start here to see complete wplua test surface.
- Cross-check `../script-tester.c` to understand script execution semantics and failure reporting.

---

## FILE: `sources/multimedia/wireplumber/tests/wplua/wplua.c`

**Purpose**
Comprehensive GLib test binary for `wplua` bindings: object wrapping, property access, signal bridging, closures, sandboxing, and data conversion between Lua and GLib/WirePlumber types.

**Important symbols / configuration**
- Custom GObject test type:
  - `TestObject` with properties: `test-string`, `test-int`, `test-uint`, `test-int64`, `test-uint64`, `test-float`, `test-double`, `test-boolean`.
  - Signals: `"change"` (action signal) and `"acquire"` (returns int).
  - Method exposed to Lua: `toggle` via `l_test_object_toggle`.
- Lua/C bridge registration:
  - `wplua_register_type_methods(..., l_test_object_new, l_test_object_methods)`.
- Core helper:
  - `test_load_and_call()` wraps `wplua_push_sandbox`, `wplua_load_buffer`, argument rotation, and `wplua_pcall`.
- Test cases cover:
  - VM lifecycle (`test_wplua_basic`)
  - Lua userdata construction / refcount behavior
  - Property set/get roundtrip
  - Lua function -> `GClosure` conversion and invalidation on VM teardown
  - Signal connect/call semantics and notify handling
  - Sandbox export/isolation behavior and immutable protections
  - `GVariant <-> Lua` conversion for dict (`a{sv}`) and array (`av`)
  - `WpProperties <-> Lua table` conversion
  - Script varargs (`...`) behavior with and without sandbox

**Dependencies**
- GLib/GObject test framework (`g_test_*`, `GObject`, `GVariant`, `GClosure`).
- WirePlumber init + Lua API (`wp_init`, `wplua_*`, `WP_DOMAIN_LUA`, sandbox flags).
- Lua C API types/functions (`lua_State`, stack ops, globals).

**Integration role**
- Acts as regression suite for wplua embedding contract used by WirePlumber scripting.
- Validates safety boundaries (sandbox) and type conversion fidelity that higher-level Lua policies depend on.

**Risks**
- Numeric conversion edge cases: tests hit representative values, not exhaustive boundaries/overflow behavior.
- Sandbox tests assert selected protections; incomplete coverage could miss privilege bypasses in other stdlib/global paths.
- Refcount and closure invalidation assertions depend on lifecycle assumptions; runtime changes may break tests without functional regressions.
- Uses inline Lua snippets; difficult to trace shared logic changes unless helper behavior (`test_load_and_call`) is understood.

**Study notes**
- Read `test_load_and_call()` first; it defines how every snippet is loaded/executed with sandbox handling.
- `test_wplua_sandbox_script` and `test_wplua_sandbox_config` are the key security-behavior references.
- Conversion tests (`convert_*`) are good anchors for expected schema mapping between Lua tables and GLib/WP containers.

