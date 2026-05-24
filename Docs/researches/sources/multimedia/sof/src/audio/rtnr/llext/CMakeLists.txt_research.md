# Research: sources/multimedia/sof/src/audio/rtnr/llext/CMakeLists.txt

Source group: `group-025790-7bee5dff246b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/rtnr/llext/CMakeLists.txt`

- **Purpose**
  - Defines how the RTNR LLEXT module is built in this directory.
  - Currently supports only a **stub** RTNR build path.

- **Important symbols / configuration**
  - `CONFIG_COMP_RTNR_STUB`: gate for whether this module can be built.
  - `sof_llext_build("rtnr" SOURCES ../rtnr.c ../rtnr_stub.c)`: registers LLEXT target `rtnr` with base + stub sources.
  - `message(FATAL_ERROR ...)`: hard-fails non-stub configurations.

- **Dependencies**
  - Depends on build-system support for `sof_llext_build(...)` (macro/function defined elsewhere).
  - Pulls sources from parent directory via relative paths (`../rtnr.c`, `../rtnr_stub.c`).

- **Integration role**
  - Acts as the LLEXT entry for RTNR under stub mode, likely enabling a minimal/runtime-loadable RTNR component.
  - Explicitly blocks full/non-stub RTNR linking until additional build logic is implemented.

- **Risks**
  - Non-stub builds are impossible here due to unconditional `FATAL_ERROR` in `else()`.
  - Relative source paths are brittle if directory layout changes.
  - Error text references `CMakeFiles.txt` (likely typo vs `CMakeLists.txt`), which may mislead debugging.

- **Study notes**
  - Inspect where `CONFIG_COMP_RTNR_STUB` is set and intended production path for non-stub RTNR.
  - Locate `sof_llext_build` definition to understand required link/library wiring for the missing branch.

---

### FILE: `sources/multimedia/sof/src/audio/rtnr/llext/llext.toml.h`

- **Purpose**
  - Preprocessor-driven TOML fragment for RTNR LLEXT module metadata used in image/packaging flow.

- **Important symbols / configuration**
  - `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML baseline.
  - `#define LOAD_TYPE "2"`: sets load-type override before including RTNR TOML.
  - `#include "../rtnr.toml"`: injects RTNR module config template/content.
  - `[module] count = __COUNTER__`: sets module count via preprocessor counter expansion.

- **Dependencies**
  - Depends on rimage config include path and preprocessing of TOML-like headers.
  - Depends on `../rtnr.toml` contents/expectations, including use of `LOAD_TYPE`.

- **Integration role**
  - Bridges RTNR component config into final LLEXT metadata with platform defaults and load-type selection.
  - Likely consumed during firmware image generation.

- **Risks**
  - `LOAD_TYPE "2"` is a magic value without in-file explanation; misinterpretation risk if enum mapping changes.
  - `__COUNTER__` can vary with include/preprocess order, which may affect reproducibility if stability is expected.
  - Relative include to `../rtnr.toml` couples this file to current tree layout.

- **Study notes**
  - Confirm meaning of load type `"2"` in rimage/SOF docs.
  - Check how `[module].count` is consumed and whether deterministic values are required across builds.

