# Research: sources/graphics/vulkan-loader/tests/live_verification/dynamic_loader_behavior/test_dynamic_loading_and_linking.cpp

Source group: `group-021954-a43af85eb9d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-loader/tests/live_verification/dynamic_loader_behavior/CMakeLists.txt`
- **Purpose:** Builds a Linux/macOS-only live-verification test matrix for dynamic linker/loader symbol resolution behavior.
- **Important configuration:** Entire block is excluded on `WIN32`; comments explicitly note reliance on `dlsym` and Linux-style library naming assumptions.
- **Key targets/symbol-shaping:**  
  - Shared libs: `dynamic_library_a/b/c` from same source with per-target compile defs `PRINT_OUTPUT_A/B/C`.  
  - Executables: `test_dynamic_linking_a_first`, `test_dynamic_linking_b_first`, `test_dynamic_linking_c_then_load`, `test_dynamic_loading`, `test_dynamic_loading_and_linking`.
- **Dependency wiring:** Libraries and tests link against `testing_framework_util`; link order is intentionally varied (`a then b` vs `b then a`) to validate symbol precedence.
- **Integration role:** Encodes the scenario space that validates statements documented in `dynamic_loading_behavior.md` (link-only, load-only, and mixed behavior).
- **Risks/notes:** Hardcoded behavior assumptions around loader semantics and platform differences; skipped on Windows rather than abstracting per-platform behavior.

### `sources/graphics/vulkan-loader/tests/live_verification/dynamic_loader_behavior/dynamic_library.cpp`
- **Purpose:** Provides exported test symbols with compile-time-controlled behavior for A/B/C libraries.
- **Important symbols:**  
  - `FRAMEWORK_EXPORT char do_logic()` returns `'A'`, `'B'`, or `'C'` depending on `PRINT_OUTPUT_*`.  
  - `FRAMEWORK_EXPORT void init()` (effective for `PRINT_OUTPUT_A`) dynamically loads A and B dylibs via static `LibraryWrapper` instances.
- **Dependencies:** `dynamic_library.h` (which pulls in framework export macros and `LibraryWrapper`).
- **Integration role:** Shared implementation reused to synthesize multiple libraries with identical symbol names but distinct runtime identity/results.
- **Risks:** `init()` uses explicit `./libdynamic_library_*.dylib` names (Apple-specific extension hardcoded), while other tests build paths via `LIB_EXT`; this asymmetry can make portability fragile.
- **Study notes:** Central trick is “same exported symbol, different backing library” to force loader precedence decisions.

### `sources/graphics/vulkan-loader/tests/live_verification/dynamic_loader_behavior/dynamic_library.h`
- **Purpose:** Common test header defining exported ABI surface, symbol-name constants, and platform library-extension macro.
- **Important symbols/config:**  
  - `DoLogicFunction`, `InitFunction` typedefs.  
  - `DO_LOGIC_FUNCTION_NAME` = `"do_logic"`, `INIT_FUNCTION_NAME` = `"init"`.  
  - `extern "C"` exports for stable symbol lookup via `dlsym`.  
  - `LIB_EXT` defaults to `dll`/`dylib`/`so` by platform.
- **Dependencies:** `util/test_defines.h`, `util/functions.h`, `util/dynamic_library_wrapper.h`, plus STL headers.
- **Integration role:** Shared contract between test executables and dynamic libs for symbol lookup and invocation.
- **Risks:** Depends on `FRAMEWORK_EXPORT` semantics from framework headers; if export macros change, symbol visibility tests can fail non-obviously.
- **Study notes:** `extern "C"` is critical: prevents C++ name mangling so string-based symbol lookup remains deterministic.

### `sources/graphics/vulkan-loader/tests/live_verification/dynamic_loader_behavior/dynamic_loading_behavior.md`
- **Purpose:** Human-readable expected behavior spec for dynamic linking/loading on Linux and macOS.
- **Core claims:**  
  - Link-only: first linked library wins for duplicate symbol names.  
  - Load-only (`dlopen`): app must query explicit handle; `RTLD_NEXT` does not discover symbols in this mode.  
  - Mixed link+load: `RTLD_NEXT` resolves to first linked exporter; explicit loading does not override that.
- **Integration role:** Serves as intent/spec that code tests are validating.
- **Risks:** Descriptive doc can drift from real platform/runtime behavior if toolchains/loaders evolve.
- **Study notes:** Treat as behavioral contract for interpreting return-code checks in the test executables.

### `sources/graphics/vulkan-loader/tests/live_verification/dynamic_loader_behavior/test_dynamic_linking.cpp`
- **Purpose:** Validates symbol resolution when binaries are linked against libraries in different orders; includes an extra “load C then inspect next” path when compiled with `PRINT_OUTPUT_C`.
- **Important flow:**  
  - Always prints `do_logic()` from linked symbols.  
  - In C-mode, loads `libdynamic_library_c`, calls `init`, verifies C handle returns `'C'`, then checks `dlsym(RTLD_NEXT, "do_logic")` returns `'A'`.
- **Dependencies:** `dynamic_library.h`, `LibraryWrapper`, `dlsym/RTLD_NEXT`.
- **Integration role:** Confirms link-order precedence remains visible via `RTLD_NEXT` even after dynamic loading chain is introduced.
- **Risks:** Uses relative paths (`./lib...`), environment-sensitive; behavior depends on loader semantics and platform support for `RTLD_NEXT`.
- **Study notes:** Return codes `1/2/3` map to specific failure points, useful for diagnosing which assumption failed.

### `sources/graphics/vulkan-loader/tests/live_verification/dynamic_loader_behavior/test_dynamic_loading.cpp`
- **Purpose:** Validates pure dynamic-loading behavior without relying on linked symbol lookup.
- **Important flow:**  
  - Loads A and B explicitly; verifies handle-specific `do_logic` yields `'A'` and `'B'`.  
  - Loads C, calls `init`, verifies C’s own symbol is `'C'`.  
  - Asserts `dlsym(RTLD_NEXT, "do_logic")` is `nullptr` in this load-only context.
- **Dependencies:** `dynamic_library.h`, `LibraryWrapper`, `dlsym`.
- **Integration role:** Implements the “Loading” section of the behavior doc.
- **Risks:** Comment says Linux-specific expectation for `RTLD_NEXT`; this may be runtime/linker-variant sensitive across Unix-like systems.
- **Study notes:** Scoped blocks intentionally exercise loader lifetime/cleanup behavior by dropping wrappers between phases.

### `sources/graphics/vulkan-loader/tests/live_verification/dynamic_loader_behavior/test_dynamic_loading_and_linking.cpp`
- **Purpose:** Validates combined scenario where executable is linked (at least to A) and also dynamically loads C.
- **Important flow:**  
  - Pre-load check: `RTLD_NEXT("do_logic")` must resolve and return `'A'`.  
  - Load C and run `init`; C handle lookup must return `'C'`.  
  - Post-load check: `RTLD_NEXT("do_logic")` must still return `'A'`.
- **Dependencies:** `dynamic_library.h`, `LibraryWrapper`, `dlsym`.
- **Integration role:** Confirms explicit dynamic loading does not alter link-order-based `RTLD_NEXT` resolution for the app’s linked set.
- **Risks:** Strongly tied to nuanced dynamic linker behavior; small linker/flags/environment differences can break expectations.
- **Study notes:** This is the direct executable counterpart to the “Linking and Loading” section in the markdown spec.

