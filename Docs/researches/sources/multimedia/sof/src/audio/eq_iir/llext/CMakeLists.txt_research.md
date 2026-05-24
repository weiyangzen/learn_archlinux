# Research: sources/multimedia/sof/src/audio/eq_iir/llext/CMakeLists.txt

Source group: `group-025755-0d6611c6bfdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/eq_iir/llext/CMakeLists.txt`

- **Purpose**
  - Declares the LLEXT build target for the EQ IIR module (`"eq_iir"`), wiring source files into a loadable extension artifact.

- **Important symbols/configuration**
  - `sof_llext_build("eq_iir" ...)`: project-specific CMake macro for building SOF loadable extensions.
  - `SOURCES`:
    - `../eq_iir.c`
    - `../eq_iir_ipc4.c`
    - `../eq_iir_generic.c`
  - `LIB openmodules`: links against the `openmodules` library set.

- **Dependencies**
  - Build-system macro support for `sof_llext_build` (defined elsewhere in SOF CMake infrastructure).
  - The three EQ source files in the parent directory.
  - `openmodules` library target availability.

- **Integration role**
  - Connects EQ IIR processing implementation into SOF’s LLEXT packaging path so it can be built/deployed as an external module rather than only built-in.

- **Risks**
  - Fragile relative paths (`../...`) if directory layout changes.
  - Missing/renamed `openmodules` target or macro definition will fail configuration/build.
  - IPC4-specific source inclusion (`eq_iir_ipc4.c`) may require matching platform/config assumptions.

- **Study notes**
  - Follow `sof_llext_build` definition to understand output type, install path, signing/metadata behavior.
  - Compare with other `llext/CMakeLists.txt` modules to confirm consistent linking and source partitioning.

---

## `sources/multimedia/sof/src/audio/eq_iir/llext/llext.toml.h`

- **Purpose**
  - Produces TOML metadata (via preprocessor-expanded header template) for the EQ IIR LLEXT module image.

- **Important symbols/configuration**
  - `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML defaults/fields.
  - `#define LOAD_TYPE "2"`: sets module load type before including module TOML.
  - `#include "../eq_iir.toml"`: pulls EQ IIR module-specific TOML content.
  - `[module]`
  - `count = __COUNTER__`: emits a unique numeric value from preprocessor counter.

- **Dependencies**
  - Rimage config include path and `platform.toml`.
  - Parent `eq_iir.toml` file content/structure.
  - Preprocessor behavior (`__COUNTER__`) during generation.

- **Integration role**
  - Bridges build-time metadata composition for rimage/signing pipeline so the EQ IIR LLEXT carries correct platform/module fields.

- **Risks**
  - `LOAD_TYPE` must match loader/runtime expectations; wrong value can break load behavior.
  - `__COUNTER__` is include-order dependent; metadata value can shift if preprocessing order changes.
  - Tight coupling to external TOML fragments (`platform.toml`, `eq_iir.toml`) can cause silent schema drift.

- **Study notes**
  - Inspect `eq_iir.toml` to see which fields are parameterized by `LOAD_TYPE`.
  - Verify how `count` is consumed downstream (packaging only vs runtime semantics).
  - Check other `llext.toml.h` files to validate whether `LOAD_TYPE "2"` is standard for this module class.

