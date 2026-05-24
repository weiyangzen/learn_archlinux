# Research: sources/graphics/mesa/src/compiler/clc/nir_load_libclc.c

Source group: `group-020837-90ab4c53f20a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/clc/clc.c`
- **Purpose**: Thin C API layer over lower-level helpers; exposes stable `bool`-returning operations for OpenCL C/SPIR/SPIR-V compile, link, parse, and specialize flows.
- **Important symbols/config**:
  - Debug env: `CLC_DEBUG` parsed via `debug_named_value` and `DEBUG_GET_ONCE_FLAGS_OPTION`.
  - Public wrappers: `clc_compile_c_to_spir*`, `clc_link_spirv`, `clc_parse_spirv`, `clc_specialize_spirv`.
  - Verbose kernel signature printer: `clc_print_kernels_info`.
- **Dependencies**: `clc_helpers.h` implementation functions (`clc_c_to_spirv`, `clc_spirv_get_kernels_info`, etc.), Mesa debug utils, SPIR-V dump utility.
- **Integration role**: Entry point used by tools/drivers to avoid directly handling LLVM/SPIRV-Tools internals and to centralize debug behavior.
- **Risks**:
  - Debug dumps can leak shader/source details to stdout.
  - Ownership contracts are implicit (`clc_free_spir*`, `clc_free_parsed_spirv`) and must be followed to avoid leaks.
- **Study notes**: Good first file to understand API shape; behavior is mostly pass-through plus debug side effects.

## FILE: `sources/graphics/mesa/src/compiler/clc/clc.h`
- **Purpose**: Public interface and data model for Mesa CLC pipeline.
- **Important symbols/config**:
  - Feature gating: `struct clc_optional_features`.
  - Compile/link args: `clc_compile_args`, `clc_linker_args`.
  - Reflection types: `clc_kernel_info`, `clc_kernel_arg`, `clc_parsed_spirv`, `clc_parsed_spec_constant`.
  - Specialization API: `clc_spirv_specialization_consts`.
  - Debug flags enum: `CLC_DEBUG_*`.
- **Dependencies**: Forward declarations for NIR/compiler options and Mesa `set`; C ABI compatible (`extern "C"`).
- **Integration role**: Contract between CLI/tooling/drivers and implementation (`clc.c` + `clc_helpers.cpp`).
- **Risks**:
  - Many booleans in `clc_optional_features`; ABI/layout assumptions matter (implementation asserts no padding).
  - Caller must provide correct specialization value type for each `SpecId`.
- **Study notes**: Treat this as canonical semantic reference for all other files in this directory.

## FILE: `sources/graphics/mesa/src/compiler/clc/clc_helpers.cpp`
- **Purpose**: Core implementation: OpenCL C -> LLVM IR -> SPIR/SPIR-V, SPIR-V parse/link/validate/specialize, LLVM init, and dump utilities.
- **Important symbols/config**:
  - `SPIRVKernelParser`: multi-pass SPIR-V parser extracting kernels, arg qualifiers, execution modes, spec constants.
  - Compile pipeline: `clc_compile_to_llvm_module`, `llvm_mod_to_spirv`, `clc_c_to_spir`, `clc_c_to_spirv`, `clc_spir_to_spirv`.
  - SPIR-V tools integration: `clc_link_spirv_binaries`, `clc_validate_spirv`, `clc_spirv_specialize`.
  - One-time LLVM setup: `clc_initialize_llvm()` via `std::once_flag`.
  - Target/version knobs: `spirv_target = SPV_ENV_UNIVERSAL_1_6`, `clc_spirv_version` translation.
- **Dependencies**: Heavy LLVM/Clang APIs, LLVMSPIRVLib, SPIRV-Tools, Mesa util/ralloc/set/dl APIs, optional embedded OpenCL headers and zstd.
- **Integration role**: Functional engine behind all exported CLC APIs; bridges Mesa driver-facing APIs to compiler toolchains.
- **Risks**:
  - Strong LLVM-version conditionals (`#if LLVM_VERSION_MAJOR ...`) increase maintenance and upgrade fragility.
  - Uses many `assert`/`UNREACHABLE`; malformed/unexpected inputs may abort in debug builds.
  - Memory ownership is manual (`malloc/free`, `strdup`), so API misuse can leak.
  - `clc_spir_to_spirv` passes `NULL` args into code path that assumes args in some branches; currently safe only if those branches are not taken.
- **Study notes**:
  - Read in order: parser class -> compile setup -> translation/link/validation/specialization.
  - Feature handling logic in `clc_compile_to_llvm_module` is the main policy surface.

## FILE: `sources/graphics/mesa/src/compiler/clc/clc_helpers.h`
- **Purpose**: Internal helper API declarations and logger macros shared by C/C++ CLC implementation files.
- **Important symbols/config**:
  - Function declarations mirroring helper implementations.
  - Logging macros: `clc_log`, `clc_error`, `clc_warning` (format -> heap string -> callback).
- **Dependencies**: `clc.h`, Mesa `u_string.h` (`asprintf`), std headers.
- **Integration role**: Boundary between wrapper layer (`clc.c`) and heavy implementation (`clc_helpers.cpp`).
- **Risks**:
  - `asprintf`-based logging allocates per message.
  - Typo in param name `out_spirvl` declaration (header only) may confuse readers but not ABI.
- **Study notes**: Small but important for understanding logging behavior and shared helper signatures.

## FILE: `sources/graphics/mesa/src/compiler/clc/mesa_clc.c`
- **Purpose**: Command-line front-end (`mesa_clc`) to compile one or more OpenCL C inputs into linked SPIR-V library output.
- **Important symbols/config**:
  - CLI options: `--in`, `--out`, `--depfile`, `--help`.
  - Compiles each input via `clc_compile_c_to_spirv`, then links with `create_library = true`.
  - Writes depfile from collected include dependencies (`struct set *deps`).
  - Enables all `clc_optional_features` via `memset(..., true, ...)`.
- **Dependencies**: CLC public API, Mesa dynarray/set/ralloc utilities, libc file I/O and getopt.
- **Integration role**: Build/runtime utility for producing libclc-style SPIR-V artifacts outside driver runtime.
- **Risks**:
  - Very permissive feature enablement may produce binaries not valid for a specific runtime target.
  - Minimal I/O error handling (e.g., no `fread`/`fwrite` result checks).
  - `-v/--verbose` parsed but not used in control flow here.
- **Study notes**: Useful reference for expected end-to-end API usage and dependency-file flow.

## FILE: `sources/graphics/mesa/src/compiler/clc/meson.build`
- **Purpose**: Build orchestration for `libmesaclc` static library and optional `mesa_clc` executable.
- **Important symbols/config**:
  - Source set: `clc.c`, `clc_helpers.cpp`, `nir_load_libclc.c`.
  - Header bundling mode: embeds `opencl-c-base.h`/`opencl-c.h` as generated C headers (`USE_STATIC_OPENCL_C_H`).
  - libclc packaging modes:
    - static embedded SPIR-V (`HAVE_STATIC_LIBCLC_*`, optional zstd compression),
    - dynamic load path (`DYNAMIC_LIBCLC_PATH`).
  - SPIRV-Tools linker workaround detection sets `HAS_SPIRV_LINK_LLVM_WORKAROUND`.
- **Dependencies**: LLVM/Clang, LLVMSPIRVLib, SPIRV-Tools, zstd (optional), Mesa internal deps.
- **Integration role**: Controls which runtime strategy `nir_load_libclc.c` and compiler paths follow via preprocessor defines.
- **Risks**:
  - Build-time feature matrix is complex; wrong combo can break runtime header/libclc discovery.
  - Explicit hard error for missing SPIRV-Tools PR5534 behavior with LLVM>=17 can block builds on older toolchains.
- **Study notes**: Critical for interpreting compile-time `#ifdef` branches in `clc_helpers.cpp` and `nir_load_libclc.c`.

## FILE: `sources/graphics/mesa/src/compiler/clc/nir_clc_helpers.h`
- **Purpose**: NIR-facing helper declarations for loading libclc shader IR.
- **Important symbols/config**:
  - Discovery: `nir_can_find_libclc`.
  - Loader: `nir_load_libclc_shader(...)`.
- **Dependencies**: NIR core types, forward decls for disk cache and SPIR-V-to-NIR options.
- **Integration role**: Small API bridge used by OpenCL/NIR consumers that need libclc as NIR.
- **Risks**: None significant in header itself; semantics depend on `nir_load_libclc.c`.
- **Study notes**: Use as top-level entry when tracing how libclc gets into NIR pipelines.

## FILE: `sources/graphics/mesa/src/compiler/clc/nir_load_libclc.c`
- **Purpose**: Loads libclc SPIR-V (static or filesystem), converts to NIR, applies required lowering/precision handling, and optionally optimizes/caches.
- **Important symbols/config**:
  - Data source abstraction: `struct clc_file`, `struct clc_data`, `open_clc_data/map_clc_data/close_clc_data`.
  - Runtime capabilities: `nir_can_find_libclc`.
  - NIR transform path:
    - `spirv_to_nir(... create_library=true ...)`
    - lower initializers/returns
    - `libclc_add_generic_variants` (global->generic pointer variant synthesis)
    - `mark_exact` via ALU pass to enforce precise FP behavior in libclc routines
    - optional conservative optimization loop.
  - Optional shader cache integration under `ENABLE_SHADER_CACHE`.
- **Dependencies**: NIR passes/builders/serialization, SPIR-V importer, Mesa blake3/disk cache, optional zstd and mmap/file APIs, compile-time macros from Meson.
- **Integration role**: Supplies preprocessed libclc NIR library ready for inlining/use by CL pipelines; central to runtime builtins availability.
- **Risks**:
  - Generic-variant synthesis relies on name mangling pattern (`U3AS1` -> `U3AS4`); brittle if upstream naming changes.
  - Different static/dynamic/zstd paths increase test surface and failure modes.
  - Precision enforcement (`nir_fp_exact`) may reduce optimization freedom/perf but is intentional for correctness.
- **Study notes**:
  - Start with `nir_load_libclc_shader`, then inspect helper open/map/close and `libclc_add_generic_variants`.
  - Meson defines (`HAVE_STATIC_LIBCLC_*`, `DYNAMIC_LIBCLC_PATH`, `HAVE_STATIC_LIBCLC_ZSTD`) are essential to understand active path.

