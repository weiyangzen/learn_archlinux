# Research: sources/multimedia/sof/src/arch/host/CMakeLists.txt

Source group: `group-025714-e8528be771ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/arch/host/CMakeLists.txt`

**Purpose**
- Defines host-architecture build settings for SOF public headers and common compiler flags.
- Configures warning behavior and conditional inclusion of host `lib` sources.

**Important symbols / configuration**
- `sof_public_headers` include paths:
  - Always: `src/arch/host/include`, `src/platform/library/include`
  - Conditional: `posix/include` when `NOT CONFIG_SOF_ZEPHYR_STRICT_HEADERS`
- Compiler capability probe:
  - `check_c_compiler_flag(-Wimplicit-fallthrough supports_implicit_fallthrough)`
  - Sets `implicit_fallthrough` only if supported.
- `sof_options` compile options (INTERFACE):
  - Debug/optimization/PIC: `-g -O3 -fPIC -DPIC`
  - Language mode: `-std=c99 -std=gnu99 -fgnu89-inline`
  - Warnings: `-Wall -Werror -Wmissing-prototypes -Wpointer-arith`
  - Selective suppressions: `-Wno-pointer-to-int-cast -Wno-int-to-pointer-cast`
  - Config injection: `-DCONFIG_LIBRARY` and `-imacros${CONFIG_H_PATH}`
- Build gating:
  - `add_subdirectory(lib)` only when `NOT BUILD_UNIT_TESTS_HOST`.

**Dependencies**
- CMake module: `CheckCCompilerFlag`.
- Expects CMake targets `sof_public_headers` and `sof_options` to already exist.
- Relies on variables/macros: `PROJECT_SOURCE_DIR`, `CONFIG_SOF_ZEPHYR_STRICT_HEADERS`, `CONFIG_H_PATH`, `BUILD_UNIT_TESTS_HOST`.

**Integration role**
- Acts as a host-specific policy layer feeding include paths and warning/ABI-related flags into downstream targets via INTERFACE propagation.
- Ensures host builds can consume generated/config headers via forced macro include (`-imacros`).

**Risks / caveats**
- Dual standard flags (`-std=c99` then `-std=gnu99`): last one wins; could confuse intent/reproducibility.
- `-Werror` may break across compiler versions/toolchains.
- Pointer cast warning suppressions may hide portability/safety issues.
- `-imacros${CONFIG_H_PATH}` is sensitive to path correctness/quoting.
- Skipping `lib` for host unit tests can create behavior drift between test and non-test builds.

**Study notes**
- Verify where `sof_public_headers` / `sof_options` are created (top-level or shared CMake).
- Trace how `CONFIG_H_PATH` is generated and whether it differs per platform/profile.
- Compare with non-host arch CMake files to identify host-only warning/stdlib assumptions.
- Check whether `CONFIG_SOF_ZEPHYR_STRICT_HEADERS` is used to enforce include hygiene in CI.

