# Research: sources/multimedia/sof/src/audio/crossover/llext/CMakeLists.txt

Source group: `group-025744-48785ed62257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/crossover/llext/CMakeLists.txt`

- **Purpose:** Declares build instructions for a SOF LLEXT module named `crossover`.
- **Important symbols/configuration:** Uses `sof_llext_build("crossover" ...)` with three source files: `../crossover.c`, `../crossover_generic.c`, `../crossover_ipc4.c`; links against `LIB openmodules`.
- **Dependencies:** Depends on the SOF CMake function `sof_llext_build` and the `openmodules` library target being available in the build graph.
- **Integration role:** This is the entry point wiring crossover DSP implementation files into a loadable extension artifact (rather than only static core linkage).
- **Risks:** Build fragility if relative paths change; silent feature skew if one crossover variant file is removed or mismatched; unresolved link issues if `openmodules` ABI/API changes.
- **Study notes:** Trace where `sof_llext_build` is defined to confirm produced artifact type and install/load path; inspect `openmodules` for exported symbols used by crossover code; compare with other LLEXT module CMake files for consistent patterns.

## `sources/multimedia/sof/src/audio/crossover/llext/llext.toml.h`

- **Purpose:** Composes module metadata/config by including platform and crossover TOML fragments, then defines module count metadata.
- **Important symbols/configuration:**  
`#include <tools/rimage/config/platform.toml>`; `#define LOAD_TYPE "2"`; `#include "../crossover.toml"`; TOML section `[module]` with `count = __COUNTER__`.
- **Dependencies:** Requires the rimage platform TOML include path, `../crossover.toml`, and a preprocessing flow that accepts C preprocessor directives inside TOML-like inputs.
- **Integration role:** Provides generated configuration input for firmware packaging/loading tooling (likely rimage), with `LOAD_TYPE` influencing loader behavior and `count` giving a deterministic module index at preprocess time.
- **Risks:** `LOAD_TYPE "2"` is opaque without enum/docs and may be mis-set; `__COUNTER__` value can vary with include order, creating non-obvious metadata shifts; portability risk if tooling/parser assumptions about CPP-in-TOML differ.
- **Study notes:** Locate authoritative meaning of `LOAD_TYPE` values and `[module].count` consumer; verify whether `__COUNTER__` is expected to start at a fixed value in this pipeline; check other `llext.toml.h` files for canonical ordering and conventions.

