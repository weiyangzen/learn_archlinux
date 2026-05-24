# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/cpp/CMakeLists.txt

Source group: `group-014422-7df682fb9aa7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/cpp/CMakeLists.txt`

**Purpose**
- Defines a minimal CMake build for a HarmonyOS native shared library module named `entry` in a Qt template.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.4.1)`: very low baseline, likely aligned with HarmonyOS toolchain compatibility.
- `project(ohosQtTemplate)`: project identifier for this template subtree.
- `NATIVERENDER_ROOT_PATH=${CMAKE_CURRENT_SOURCE_DIR}`: root path alias used for includes.
- `include_directories(...)`: adds current dir and `include/`.
- `add_library(entry SHARED hello.cpp)`: builds shared object from `hello.cpp`.
- `target_link_libraries(entry PUBLIC libace_napi.z.so)`: links against HarmonyOS N-API runtime bridge.

**Dependencies**
- CMake toolchain for HarmonyOS native build.
- `libace_napi.z.so` (critical runtime dependency for exported N-API module registration/execution).

**Integration role**
- Produces the native `entry` module consumed by HarmonyOS app-side JS/ArkTS through N-API.
- Serves as template scaffolding for Qt HarmonyOS native extension entrypoint.

**Risks**
- Uses directory-wide `include_directories` (non-target-scoped), which can leak include paths.
- Hardcoded library name may break across SDK/version variants.
- No compile options / warnings / standards pinned; behavior depends on external toolchain defaults.

**Study notes**
- Verify actual output artifact name/path expected by HarmonyOS package tooling.
- Check whether modern target-scoped includes (`target_include_directories`) are preferable in surrounding Qt template conventions.

---

### `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/cpp/hello.cpp`

**Purpose**
- Implements a minimal HarmonyOS N-API native module exposing one function, `add`, and registers it as module `"entry"`.

**Important symbols / configuration**
- `Add(napi_env, napi_callback_info)`: callback that reads two args and returns numeric sum.
- `Init(...)`: defines exported property descriptor `{ "add", ..., Add, ... }`.
- `napi_module demoModule`: module metadata with `nm_modname = "entry"` and register func `Init`.
- `RegisterEntryModule()` with constructor attribute: auto-registers module at load via `napi_module_register`.

**Dependencies**
- `napi/native_api.h` and HarmonyOS N-API runtime.
- Implicit ABI contract with JS/ArkTS caller for function name and argument expectations.

**Integration role**
- Native boundary example for template apps: validates load path and JS-to-native call flow.
- Works as starter code for extending native functions in Qt HarmonyOS integration.

**Risks**
- No status/error checks on `napi_*` calls (`napi_get_cb_info`, `napi_typeof`, `napi_get_value_double`, etc.).
- Type validation is computed (`valuetype0/1`) but never enforced.
- `requireArgc` is unused; arg count validation missing.
- Potential undefined behavior if called with fewer args/non-numbers (failed conversions ignored).
- No exception signaling (`napi_throw_*`) on invalid input.

**Study notes**
- Harden by checking each `napi_status`, verifying `argc == 2`, and enforcing `napi_number` types.
- Add tests from JS/ArkTS side for invalid/missing args and module load behavior.
- Confirm whether Qt template intends strict sample brevity or production-safe N-API patterns.

