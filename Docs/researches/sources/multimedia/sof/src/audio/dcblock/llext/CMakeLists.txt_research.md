# Research: sources/multimedia/sof/src/audio/dcblock/llext/CMakeLists.txt

Source group: `group-025747-5b46ba4d48ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/dcblock/llext/CMakeLists.txt`

- **Purpose**
  - Defines build wiring for the `dcblock` low-latency extension (`llext`) module in SOF.
  - Registers sources and target library via `sof_llext_build(...)`.

- **Important symbols / configuration**
  - `sof_llext_build("dcblock" ...)`: likely a project macro that packages an extension module.
  - `SOURCES`:
    - `../dcblock.c`
    - `../dcblock_generic.c`
    - `../dcblock_hifi3.c`
    - `../dcblock_hifi4.c`
    - `../dcblock_ipc4.c`
  - `LIB openmodules`: links or groups output under the `openmodules` library set.

- **Dependencies**
  - Build-system dependency on the SOF CMake macro `sof_llext_build`.
  - Source-level dependency on multiple platform/variant DC-block implementations (generic + HiFi3/HiFi4 + IPC4-facing logic).

- **Integration role**
  - Acts as the module assembly point for all DC-block variants used by the loadable extension artifact.
  - Connects algorithm code to extension packaging pipeline (instead of a monolithic static-only build).

- **Risks / caveats**
  - Multiple architecture-specific source files in one module can create symbol-selection/duplicate-definition risk if guards are misconfigured.
  - IPC4 and architecture-specific paths suggest runtime/compile-time routing complexity; build must match target DSP family and firmware IPC model.

- **Study notes**
  - Next files to inspect for behavior split: `dcblock*.c` to see dispatch strategy and conditional compilation.
  - Also inspect definition of `sof_llext_build` and `openmodules` in top-level build scripts to confirm output type and linkage semantics.

---

## FILE: `sources/multimedia/sof/src/audio/dcblock/llext/llext.toml.h`

- **Purpose**
  - Preprocessed TOML template for the `dcblock` llext module metadata.
  - Composes platform defaults + module-specific config + module table entry.

- **Important symbols / configuration**
  - `#include <tools/rimage/config/platform.toml>`: imports platform-wide TOML defaults.
  - `#define LOAD_TYPE "2"`: sets module load type before including module TOML.
  - `#include "../dcblock.toml"`: injects DC-block module configuration.
  - `[module]` with `count = __COUNTER__`: auto-incremented module index during preprocessing.

- **Dependencies**
  - Depends on rimage config include path and preprocessor-based TOML generation flow.
  - Depends on sibling `dcblock.toml` contents for actual module descriptor fields.

- **Integration role**
  - Provides metadata consumed by image/signing/build tooling (likely rimage pipeline) for packaging the DC-block extension.
  - Bridges code module and firmware module registry via generated TOML entries.

- **Risks / caveats**
  - `LOAD_TYPE "2"` meaning is not self-describing here; incorrect value could break load/runtime behavior.
  - `__COUNTER__` ordering is sensitive to include/preprocess sequence; module index stability may depend on build ordering.
  - Hidden coupling to external `platform.toml` defaults may change behavior across platforms/tool versions.

- **Study notes**
  - Verify semantics of `LOAD_TYPE` in SOF/rimage docs or nearby module templates.
  - Inspect generated TOML output in build artifacts to confirm final `module` section and index values.

