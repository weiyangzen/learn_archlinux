# Research: sources/multimedia/sof/src/audio/level_multiplier/llext/CMakeLists.txt

Source group: `group-025763-e99d4f7c405e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/level_multiplier/llext/CMakeLists.txt`

- **Purpose**: Declares build recipe for an SOF loadable extension module named `level_multiplier`.
- **Important symbols/configuration**:
  - `sof_llext_build("level_multiplier" ...)`: SOF-specific CMake macro for LLEXT packaging/build.
  - `SOURCES` includes:
    - `../level_multiplier.c` (core implementation entry points likely shared)
    - `../level_multiplier-generic.c` (portable path)
    - `../level_multiplier-hifi3.c`, `../level_multiplier-hifi5.c` (arch/DSP-optimized paths)
    - `../level_multiplier-ipc4.c` (IPC4 integration/config path)
  - `LIB openmodules`: links against `openmodules` library target.
- **Dependencies**:
  - Depends on SOF build system providing `sof_llext_build`.
  - Depends on source files one directory up and `openmodules` target being available.
- **Integration role**:
  - Bridges core level-multiplier algorithm code into an externally loadable module artifact rather than only built-in firmware.
  - Combines generic + platform-specific + IPC-specific source units into one module target.
- **Risks / watch points**:
  - Multi-arch files compiled together may rely on preprocessor guards; missing guards can cause symbol conflicts or dead code inclusion.
  - Build/link fragility if `openmodules` target naming or availability changes.
  - IPC4-specific source inclusion can create coupling to IPC version assumptions.
- **Study notes**:
  - Check `sof_llext_build` macro definition to understand output artifacts, install location, signing/packing steps.
  - Inspect `level_multiplier-*.c` for compile-time feature gates and symbol visibility strategy.

## FILE: `sources/multimedia/sof/src/audio/level_multiplier/llext/llext.toml.h`

- **Purpose**: Composes module metadata/config for the LLEXT package by including platform and module TOML fragments with a specific load type.
- **Important symbols/configuration**:
  - `#include <tools/rimage/config/platform.toml>`: injects platform-level TOML settings.
  - `#define LOAD_TYPE "2"`: sets module load type before including module TOML.
  - `#include "../level_multiplier.toml"`: imports level-multiplier module descriptor.
  - `[module]` + `count = __COUNTER__`: emits a module section with a compile-time counter value.
- **Dependencies**:
  - Requires rimage/platform TOML header path and `../level_multiplier.toml` to exist and be include-compatible.
  - Relies on C preprocessor expansion semantics for TOML generation.
- **Integration role**:
  - Acts as the LLEXT TOML assembly point consumed during module packaging/signing.
  - Provides deterministic injection point for load semantics (`LOAD_TYPE`) used by included descriptor content.
- **Risks / watch points**:
  - `LOAD_TYPE "2"` meaning is implicit here; mismatch with loader/runtime expectations can break module load behavior.
  - `__COUNTER__` can vary with include order/expansion context, potentially affecting reproducibility if multiple generated sections exist.
  - Preprocessor-driven TOML composition is fragile to formatting/include-order changes.
- **Study notes**:
  - Trace where generated TOML is consumed (likely rimage pipeline) to confirm required keys and `LOAD_TYPE` enum meaning.
  - Compare with other SOF LLEXT `llext.toml.h` files to validate consistency and expected `[module].count` usage.

