# Research: sources/multimedia/sof/test/cmocka/cmocka-xtensa-gcc-toolchain.cmake

Source group: `group-026094-7046360310e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/test/cmocka/CMakeLists.txt`
- **Purpose:** Top-level CMake orchestration for SOF `cmocka` unit tests: choose test toolchain/simulator, provide `cmocka` library, generate mock linker script, define shared mock library, and expose `cmocka_test()` helper for per-test executables.
- **Important symbols/configuration:** `BUILD_UNIT_TESTS_HOST`, `BUILD_UNIT_TESTS_XTENSA_GCC`, default Xtensa XCC path; `UT_CC_CONFIG`, `UT_TOOLCHAIN`, `SIMULATOR`; optional `CMOCKA_DIRECTORY` for prebuilt lib; `ExternalProject_Add(cmocka_git)` for local build; `CONFIG_CAVS`/`CONFIG_ACE` include wiring; generated `memory_mock.x`; `cmocka_test()` adds `-DUNIT_TEST`, `-D_UINTPTR_T_DEFINED`, numeric feature defines.
- **Dependencies:** CMake `ExternalProject`; network/git access to `https://github.com/thesofproject/cmocka` when not prebuilt; toolchain files in same dir; `xt-run` for Xtensa execution; `ctest`; project macros/functions (`add_local_sources`, `sof_append_relative_path_definitions`, `sof_options`).
- **Integration role:** This is the test harness hub for `test/cmocka/src` (via `add_subdirectory(src)`), standardizing link flags, common mocks, include paths, and test registration behavior across host/Xtensa targets.
- **Risks:** Unpinned external repo revision can affect reproducibility; `UPDATE_DISCONNECTED` avoids frequent fetches but can hide stale/out-of-sync vendor state; global `link_libraries(common_mock)` can create broad link side effects; host skips running `alloc` test (coverage gap); Xtensa GCC adds `-nostdlib` and explicit libs, making link behavior fragile across toolchain versions.
- **Study notes:** Verify where `TOOLCHAIN` is defined for Xtensa GCC path; inspect `test/cmocka/src` for per-test assumptions about `memory_mock.x`; check whether external project pinning exists elsewhere (tag/commit override).

### FILE: `sources/multimedia/sof/test/cmocka/cmocka-host-gcc-toolchain.cmake`
- **Purpose:** Toolchain file used to build `cmocka` for host-side unit tests in a “Generic” CMake system context.
- **Important symbols/configuration:** Forces compiler IDs to GNU, sets `CMAKE_C_COMPILER=gcc`, configures root-path find modes, injects `-std=gnu99` via `add_definitions`.
- **Dependencies:** Host `gcc`, linker/binutils tools, PATH environment.
- **Integration role:** Passed as `-DCMAKE_TOOLCHAIN_FILE` to `ExternalProject_Add(cmocka_git)` so third-party `cmocka` compiles with host settings compatible with SOF unit-test expectations.
- **Risks:** `find_program(... NAMES "$ld"/"$ar")` appears shell-style and may not resolve as intended in CMake; forced compiler-ID variables can bypass normal detection and mask environment misconfiguration.
- **Study notes:** Confirm whether `$ld`/`$ar` naming is intentional in this repo’s CMake conventions or a latent portability issue.

### FILE: `sources/multimedia/sof/test/cmocka/cmocka-xtensa-gcc-toolchain.cmake`
- **Purpose:** Toolchain file for building `cmocka` with Xtensa GCC cross-compiler.
- **Important symbols/configuration:** Requires `TOOLCHAIN` prefix; sets `CROSS_COMPILE="${TOOLCHAIN}-"`; compiler `${CROSS_COMPILE}gcc`; `CMAKE_REQUIRED_FLAGS="-nostdlib"` for flag checks; GNU IDs forced; generic root-path behavior; `-std=gnu99`.
- **Dependencies:** Xtensa GCC/binutils toolchain in PATH matching `TOOLCHAIN` prefix.
- **Integration role:** Enables the `BUILD_UNIT_TESTS_XTENSA_GCC` path in the main CMake file and aligns third-party `cmocka` build with cross-test link constraints.
- **Risks:** Hard dependency on correctly-set `TOOLCHAIN`; `-nostdlib` can break feature checks or produce surprising configure outcomes if not consistently mirrored in final link steps.
- **Study notes:** Cross-check with main `CMakeLists.txt` extra link additions (`gcc`, `c`, `-nostdlib`) to ensure consistent ABI/runtime assumptions.

### FILE: `sources/multimedia/sof/test/cmocka/cmocka-xtensa-xt-toolchain.cmake`
- **Purpose:** Toolchain file for Xtensa XCC-based `cmocka` builds (default Xtensa test path).
- **Important symbols/configuration:** `CROSS_COMPILE="xt-"`; compiler `xt-xcc`; forced GNU compiler IDs; binutils discovery via `xt-` prefixed tools; generic root-path behavior; `-std=gnu99`.
- **Dependencies:** Xtensa XCC toolchain (`xt-xcc`, `xt-ld`, `xt-ar`, etc.) available in PATH.
- **Integration role:** Backs default `BUILD_UNIT_TESTS` Xtensa flow in main CMake and pairs with `xt-run` simulator execution.
- **Risks:** Forcing compiler ID to GNU while using XCC can hide compiler-specific incompatibilities; strong PATH dependence for prefixed tools.
- **Study notes:** Check whether downstream flags/options assume GCC semantics and whether XCC-specific quirks are handled elsewhere.

### FILE: `sources/multimedia/sof/test/cmocka/memory_mock.x.in`
- **Purpose:** Template linker script for unit tests, preprocessed from C to produce `memory_mock.x`.
- **Important symbols/configuration:** Includes `include/mock_memory.h`; defines sections `.static_uuid_entries` and `.static_log_entries` (aligned 1024); exports heap/platform symbols (`_system_heap`, `_module_heap`, `_buffer_heap`, etc.) from macro bases like `HEAP_SYSTEM_0_BASE`; `INSERT AFTER .text`.
- **Dependencies:** Preprocessor macros from `mock_memory.h`; generation step in main CMake uses `${CMAKE_C_COMPILER} -E -DLINKER -P`.
- **Integration role:** Linked into each cmocka test via `-T<generated_script>` to provide expected memory/layout symbols used by test/mocked platform code.
- **Risks:** Symbol/base macro drift can silently invalidate test memory model; linker-script semantics (`COPY`, `INSERT AFTER`) may vary across linkers/toolchains; relies on section naming conventions in objects.
- **Study notes:** Review `mock_memory.h` for actual base values and conditional paths; verify which tests consume `_system_*` / `_runtime_*` symbols directly.

