# Research: sources/multimedia/sof/src/debug/tester/tester_simple_dram_test.h

Source group: `group-025830-7671eb63254a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/debug/tester/CMakeLists.txt`
- **Purpose**: Controls how the tester module is built under Zephyr, either built-in or as an LLEXT loadable module.
- **Important symbols/config**:
  - `base_files`: `tester.c`, `tester_dummy_test.c`, `tester_simple_dram_test.c`.
  - `CONFIG_COMP_TESTER=="m"` + `CONFIG_LLEXT` defined: builds `llext/` subdir and adds dependency `app -> tester`.
  - `CONFIG_COMP_TESTER=="y"`: compiles sources into Zephyr library.
- **Dependencies**: Zephyr build helpers (`is_zephyr`, `zephyr_library_sources`), optional `llext` subdirectory.
- **Integration role**: Build gate between Kconfig tristate and actual module linkage mode.
- **Risks**:
  - `m` path is conditional on `CONFIG_LLEXT`; missing it silently avoids normal source inclusion.
  - Non-Zephyr path is absent here; behavior relies on broader SOF build system.
- **Study notes**: Pair this with `Kconfig` and `#if CONFIG_COMP_TESTER_MODULE` in `tester.c` to understand static vs modular packaging.

### `sources/multimedia/sof/src/debug/tester/Kconfig`
- **Purpose**: Declares feature toggle for tester component.
- **Important symbols/config**:
  - `config COMP_TESTER` as `tristate`.
  - `default n`.
  - `depends on IPC_MAJOR_4`.
- **Dependencies**: IPC4-only firmware configuration.
- **Integration role**: Top-level switch enabling CI/debug test harness code in firmware.
- **Risks**: Enabling in production images increases attack/debug surface by exposing test harness logic.
- **Study notes**: `tristate` aligns with built-in (`y`) or module (`m`) flow used by CMake and `tester.c`.

### `sources/multimedia/sof/src/debug/tester/README.md`
- **Purpose**: Design/usage documentation for tester pseudo-component.
- **Important symbols/config**:
  - Enable with `CONFIG_COMP_TESTER=y`.
  - IPC4 module behavior and runtime test selection model.
  - Mentions `tester.toml` and `llext_offset_calc` for module config synchronization.
- **Dependencies**: CI tooling/topology or IPC command path, IPC4 runtime.
- **Integration role**: Explains why tester exists (CI-only low-level validation) and how to extend test cases.
- **Risks**: Documentation highlights deliberate exposure of internal testing hooks; should remain excluded from standard release payloads.
- **Study notes**: Extension guidance points directly to switch additions in `tester.c` and new `tester_test_case_interface` implementations.

### `sources/multimedia/sof/src/debug/tester/tester.c`
- **Purpose**: Core tester module adapter; dispatches lifecycle hooks to selected test-case implementation.
- **Important symbols/config**:
  - `struct tester_init_config { ipc4_base_module_cfg; int32_t test_type; }`.
  - `tester_init()` validates `cfg->size`, allocates coherent module-private state, selects test interface by `test_type`.
  - Supported cases: `TESTER_MODULE_CASE_DUMMY_TEST`, `TESTER_MODULE_CASE_SIMPLE_DRAM_TEST`.
  - `tester_process()` delegates optional per-test process hook, then default pass-through/copy-or-silence behavior via `do_copy`.
  - Dual packaging:
    - `#if CONFIG_COMP_TESTER_MODULE`: LLEXT manifest (`SOF_LLEXT_MODULE_MANIFEST`).
    - `#else`: built-in module registration (`DECLARE_MODULE_ADAPTER`, `SOF_MODULE_INIT`).
- **Dependencies**: SOF module adapter APIs, source/sink APIs, UUID/manifest macros, test interface objects from `tester_dummy_test.*` and `tester_simple_dram_test.*`.
- **Integration role**: Bridge between IPC/module lifecycle and test-case-specific logic; keeps single module UUID while multiplexing tests.
- **Risks**:
  - Strict init blob size check can fail if host-side ABI/config packing mismatches.
  - `tester_process()` assumes `sources[0]`/`sinks[0]` exist and are valid per pipeline contract.
  - Unknown `test_type` hard-fails init.
- **Study notes**: Main extension point is the `switch` in `tester_init`; all test case hooks are optional and safely null-checked.

### `sources/multimedia/sof/src/debug/tester/tester.h`
- **Purpose**: Public internal contract for tester framework and pluggable test cases.
- **Important symbols/config**:
  - Test IDs: `TESTER_MODULE_CASE_NO_TEST`, `...DUMMY_TEST`, `...SIMPLE_DRAM_TEST`.
  - `struct tester_test_case_interface`: optional hook table mirroring module lifecycle + context pointer + `do_copy` output in `process`.
  - `struct tester_module_data`: selected interface, type, per-case context.
- **Dependencies**: `module/module/interface.h`, SOF processing module/bind types.
- **Integration role**: Decouples generic tester module from individual test logic modules.
- **Risks**: ABI coupling between this interface and each test case; signature drift breaks dispatch.
- **Study notes**: `do_copy` flag is key semantic extension beyond standard module callbacks.

### `sources/multimedia/sof/src/debug/tester/tester.toml`
- **Purpose**: Module/topology description entry for `TESTER`, with platform-specific performance/config tuples.
- **Important symbols/config**:
  - Module identity: `name="TESTER"`, `uuid=UUIDREG_STR_TESTER`, `module_type="7"`, `auto_start="0"`.
  - `load_type` macro-driven (`LOAD_TYPE`, default `"0"`).
  - Pin capabilities and extensive `mod_cfg` tables for `CONFIG_METEORLAKE` vs `CONFIG_LUNARLAKE/ACE30/ACE40`.
  - `index = __COUNTER__`.
- **Dependencies**: Preprocessor-style config defines, UUID registry macro, platform Kconfig symbols.
- **Integration role**: Supplies manifest/topology metadata and per-instance config values consumed by firmware/module loader pipeline.
- **Risks**:
  - Large platform tables are maintenance-heavy; easy to introduce mismatched tuple values.
  - Behavior varies by SoC compile flag; missing platform branch means no `mod_cfg` here.
- **Study notes**: For new test variants, this file is part of the config surface mentioned in README.

### `sources/multimedia/sof/src/debug/tester/tester_dummy_test.c`
- **Purpose**: Minimal reference test case implementation for tester framework.
- **Important symbols/config**:
  - Context struct: `tester_module_dummy_test_data { bool do_copy_data; }`.
  - `dummy_test_case_process()` toggles `do_copy` every call (alternates pass-through vs silence path in base module).
  - Exports `tester_interface_dummy_test` with `init/process/free`.
- **Dependencies**: `tester.h` via header, SOF alloc/free and module types.
- **Integration role**: Sanity/bring-up test path to validate control/data flow through tester dispatch.
- **Risks**: Deterministic alternation may disrupt normal stream continuity by design; only appropriate for test pipelines.
- **Study notes**: Good template for adding new cases: tiny context + subset of hook table.

### `sources/multimedia/sof/src/debug/tester/tester_dummy_test.h`
- **Purpose**: Declares exported dummy test interface object.
- **Important symbols/config**: `extern const struct tester_test_case_interface tester_interface_dummy_test;`.
- **Dependencies**: Includes `tester.h`.
- **Integration role**: Allows `tester.c` to bind dummy implementation at runtime by test type.
- **Risks**: Minimal; mostly header hygiene and include guard correctness.
- **Study notes**: Mirrors pattern used by other test-case headers.

### `sources/multimedia/sof/src/debug/tester/tester_simple_dram_test.c`
- **Purpose**: DRAM/L3-oriented test case validating memory placement and executing with L3 heap assumptions.
- **Important symbols/config**:
  - `validate_l3_memory()` checks pointer in `[L3_MEM_BASE_ADDR, L3_MEM_BASE_ADDR + L3_MEM_SIZE)`.
  - `simple_dram_test_case_init()` requires `CONFIG_L3_HEAP`, allocates with `SOF_MEM_FLAG_L3`, validates context pointer and function pointers are in L3.
  - Uses `__cold` and `assert_can_be_cold()` in hooks.
  - Process behavior also toggles `do_copy` every cycle.
  - Exports `tester_interface_simple_dram_test`.
- **Dependencies**: Memory layout macros/constants (`L3_*`), SOF allocator flags, tester interface contract.
- **Integration role**: Specialized CI check for DRAM/L3 execution and placement correctness.
- **Risks**:
  - Hard-fails with `-EINVAL` when `CONFIG_L3_HEAP` disabled.
  - Assumes code/data placement policy where tested function pointers should reside in L3; toolchain/linker/layout drift can break this.
- **Study notes**: This is more of a placement/assertion test than functional audio transform; failure likely indicates memory/link script/config issues.

### `sources/multimedia/sof/src/debug/tester/tester_simple_dram_test.h`
- **Purpose**: Declares exported simple-DRAM test interface object.
- **Important symbols/config**: `extern const struct tester_test_case_interface tester_interface_simple_dram_test;`.
- **Dependencies**: Includes `tester.h`.
- **Integration role**: Enables runtime binding from `tester.c` switch-case.
- **Risks**:
  - End comment says `/* TESTER_DUMMY_TEST */` while guard is `TESTER_SIMPLE_DRAM_TEST` (comment typo; functional impact none).
- **Study notes**: Keep header naming/comment consistency to reduce maintenance confusion.

