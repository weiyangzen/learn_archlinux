# Research: sources/desktop/glib/gmodule/tests/libmoduletestplugin_a.c

Source group: `group-009897-8ee9b8f52f82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gmodule/tests/cxx.cpp`
- **Purpose:** Compile-time smoke test that `<gmodule.h>` is valid in C++ mode.
- **Important symbols/config:** Includes `gmodule.h`; `main()` returns `0`; no runtime assertions.
- **Dependencies:** C++ compiler (`have_cxx` in Meson), GModule headers.
- **Integration role:** Wired by `meson.build` as `cxx` plus per-standard variants (`cxx-<std>`), using `exitcode` protocol.
- **Risks:** Very shallow coverage; only detects header-level C++ compatibility breakages, not runtime ABI/API issues.
- **Study notes:** Useful sentinel for C/C++ interop regressions in public headers.

## `sources/desktop/glib/gmodule/tests/libmoduletestplugin_a.c`
- **Purpose:** Test module A exporting symbols/state for dynamic loading and symbol-resolution behavior checks.
- **Important symbols/config:**  
  `gplugin_a_state` (exported mutable state), `gplugin_a_func`, `gplugin_clash_func`, `g_clash_func`, `gplugin_say_boo_func`, `gplugin_a_module_func(GModule*)`.
- **Dependencies:** GModule API (`g_module_symbol`, `g_module_error`), GLib printing (`g_print`), process exit on failure (`exit(1)`).
- **Integration role:** Built both as shared module and shared library in Meson; consumed by `module-test.c` to validate per-module/global symbol clashes and cross-module lookup.
- **Risks:** Uses global mutable string pointer state; hard process exit in helper function can terminate test subprocess abruptly; function-pointer cast assumes correct signature.
- **Study notes:** `gplugin_a_module_func()` is key: it resolves a symbol from an arbitrary `GModule*`, exercising indirect lookup and invocation.

## `sources/desktop/glib/gmodule/tests/libmoduletestplugin_b.c`
- **Purpose:** Test module B with lifecycle hooks to verify init/unload behavior and clash scenarios.
- **Important symbols/config:**  
  `gplugin_b_state`, `g_module_check_init`, `g_module_unload`, plus same clash/test funcs as module A.
- **Dependencies:** GModule hook conventions (`g_module_check_init` returns `NULL` on success), GLib/GModule types.
- **Integration role:** Counterpart to plugin A in `module-test.c`; provides observable state transitions (`"check-init"`, `"unloaded"`, etc.).
- **Risks:** Same mutable global state pointer pattern; behavior depends on loader honoring unload semantics across platforms/build modes.
- **Study notes:** `g_module_check_init` side effect is used by tests to confirm module initialization timing.

## `sources/desktop/glib/gmodule/tests/max-version.c`
- **Purpose:** Compile-time API-availability test under constrained GLib version macros, with minimal runtime harness.
- **Important symbols/config:**  
  Fallback defines `GLIB_VERSION_MIN_REQUIRED` and `GLIB_VERSION_MAX_ALLOWED` to `GLIB_VERSION_2_26` if unset; test case `/max-version/tested-at-compile-time`.
- **Dependencies:** GLib test framework (`g_test_*`), `g_debug`, `g_module_supported`.
- **Integration role:** Ensures headers compile under strict max-version settings and links against GModule.
- **Risks:** Runtime test is intentionally trivial; primarily guards compile-time compatibility, not behavior.
- **Study notes:** Good pattern for catching accidental use of newer APIs in supposedly older-compat code.

## `sources/desktop/glib/gmodule/tests/meson.build`
- **Purpose:** Build/test orchestration for GModule tests, plugins/libraries, installed-tests metadata, and pkg-config validation.
- **Important symbols/config:**
  - `gmodule_tests` map drives executable creation and `test()` registration.
  - Conditional C++ tests under `have_cxx`, including `cxx_standards`.
  - `module_suffix='so'` on Darwin to preserve historical GModule expectations.
  - Builds both `shared_module` and `shared_library` variants for `moduletestplugin_{a,b}` when `glib_build_shared`.
  - `module-test-library` vs `module-test-plugin` distinguished by `-DMODULE_TYPE="library|plugin"`.
  - `can_fail: glib_build_static_only` marks expected failures in static-only builds.
  - Test env sets `G_TEST_SRCDIR` / `G_TEST_BUILDDIR`.
  - Optional pkg-config tests for `gmodule-no-export-2.0`, `gmodule-export-2.0`, `gmodule-2.0`.
- **Dependencies:** Meson variables/toolchain context (`libglib_dep`, `libgmodule_dep`, `thread_dep`, `bash`, `pkg-config`, installed-tests templates).
- **Integration role:** Central glue that makes runtime test matrix cover module type, C++ header compatibility, install metadata, and pkg-config correctness.
- **Risks:** Platform-conditional suffix and dynamic-loading assumptions are fragile; static-only mode reduces coverage; many implicit external variables from parent Meson scope.
- **Study notes:** This file encodes most test-matrix intent; read first when diagnosing missing/xfailing test coverage.

## `sources/desktop/glib/gmodule/tests/module-test.c`
- **Purpose:** Main behavioral test suite for GModule loading, symbol resolution, clash handling, invalid `.la` handling, and local binding isolation.
- **Important symbols/config:**
  - Global state probes: `global_state`, `gplugin_a_state`, `gplugin_b_state`.
  - Exported `g_clash_func` in test executable for global-symbol collision checks.
  - Helpers: `compare()`, `test_states()` enforce expected side effects.
  - `test_module_basics()`:
    - Opens self/module A/module B with `g_module_open_full`.
    - Resolves and executes symbols (`g_module_symbol`).
    - Verifies plugin init state (`"check-init"` from module B).
    - Exercises global and per-plugin name clashes.
    - Exercises cross-module invocation via plugin A’s `gplugin_a_module_func`.
    - Uses subprocess isolation (`g_test_subprocess` / `g_test_trap_subprocess`).
  - `test_module_invalid_libtool_archive()` checks empty `.la` load fails with `G_MODULE_ERROR_FAILED`.
  - `test_local_binding()` checks `G_MODULE_BIND_LOCAL` does not leak symbols globally (skips Win32/Cygwin).
- **Dependencies:** GLib test framework, GModule runtime loader, `glib/gstdio.h` temp-file helpers, platform macros (`_MSC_VER`, `G_PLATFORM_WIN32`, `GLIB_STATIC_COMPILATION`, `__CYGWIN__`).
- **Integration role:** Primary runtime validation for artifacts produced by `meson.build` (`moduletestplugin_*_{plugin|library}`).
- **Risks:** Heavy dependence on platform loader semantics and symbol visibility rules; subprocess boundaries are required to avoid cross-test contamination; global mutable state makes test ordering sensitivity possible without reset discipline.
- **Study notes:** This is the canonical spec of expected GModule symbol-binding behavior in this directory; map each assertion back to plugin A/B exported symbols when debugging failures.

