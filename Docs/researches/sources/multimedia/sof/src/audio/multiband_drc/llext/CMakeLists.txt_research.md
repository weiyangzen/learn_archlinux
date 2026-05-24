# Research: sources/multimedia/sof/src/audio/multiband_drc/llext/CMakeLists.txt

Source group: `group-025781-c19fc90d1761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/multiband_drc/llext/CMakeLists.txt`

- **Purpose**: Defines build instructions for an SOF loadable extension (`llext`) module named `multiband_drc`.
- **Important symbols/configuration**:
  - `sof_llext_build("multiband_drc" ...)`: SOF-specific CMake macro for producing an extension artifact.
  - `SOURCES`: pulls in:
    - `../multiband_drc.c`
    - `../multiband_drc_generic.c`
    - `../multiband_drc_ipc4.c`
  - `LIB openmodules`: links against the `openmodules` library target.
- **Dependencies**:
  - SOF build system must provide `sof_llext_build`.
  - Source files in parent directory implement core + generic + IPC4-specific behavior.
  - `openmodules` target/library must exist and be link-compatible.
- **Integration role**:
  - Bridges core multiband DRC implementation into an LLEXT packaging path, likely enabling dynamic module loading rather than static-only integration.
- **Risks / attention points**:
  - Relative `../` source paths are fragile if directory layout changes.
  - Mixed generic/IPC4 sources in one module may require strict compile-time guards to avoid ABI/runtime mismatches.
  - Missing/renamed `openmodules` target breaks linkage.
- **Study notes**:
  - Locate `sof_llext_build` definition to confirm produced artifact type and install path.
  - Compare with other audio `llext/CMakeLists.txt` files to identify standard flags/versioning patterns.
  - Inspect `multiband_drc_ipc4.c` for interface boundaries and whether IPC3 is excluded or handled elsewhere.

## FILE: `sources/multimedia/sof/src/audio/multiband_drc/llext/llext.toml.h`

- **Purpose**: Generates/assembles TOML module metadata via C-preprocessor composition for the multiband DRC LLEXT module.
- **Important symbols/configuration**:
  - `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML defaults/settings.
  - `#define LOAD_TYPE "2"`: sets load type before including module TOML; value `"2"` is semantically important but meaning is not shown in this snippet.
  - `#include "../multiband_drc.toml"`: injects module-specific TOML content.
  - `[module]` + `count = __COUNTER__`: emits module section with a preprocessor-generated counter value.
- **Dependencies**:
  - rimage config include path and preprocessing pipeline.
  - `../multiband_drc.toml` must consume/expect `LOAD_TYPE`.
  - Toolchain must allow `__COUNTER__` in this generation flow.
- **Integration role**:
  - Serves as the metadata entry point used during image/module packaging; combines platform config and module config into final manifest consumed by SOF tooling/runtime.
- **Risks / attention points**:
  - `LOAD_TYPE` is string-typed; mismatch with expected numeric/string schema could cause packaging/runtime parse issues.
  - `__COUNTER__` may reduce determinism if include ordering changes across builds.
  - Tight coupling to relative path (`../multiband_drc.toml`) and shared platform template can break silently if schema evolves.
- **Study notes**:
  - Check generated TOML output to verify exact resolved `[module]` fields.
  - Trace meaning of load type `"2"` in SOF/rimage docs or other module headers.
  - Compare with sibling `llext.toml.h` files to confirm whether `count = __COUNTER__` is standardized or module-specific.

