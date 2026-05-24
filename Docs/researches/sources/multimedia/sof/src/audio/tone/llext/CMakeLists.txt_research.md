# Research: sources/multimedia/sof/src/audio/tone/llext/CMakeLists.txt

Source group: `group-025822-be242745f997`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/tone/llext/CMakeLists.txt`

- **Purpose**: Defines the LLEXT (loadable extension) build target for the Tone module.
- **Important symbols/config**:
  - `sof_llext_build("tone" ...)`: registers a loadable module target named `tone`.
  - `SOURCES ../tone.c ../tone-ipc4.c`: explicitly compiles common tone logic plus IPC4-specific glue.
  - `LIB openmodules`: links against shared module-extension support library.
- **Dependencies**:
  - Source dependencies: `tone.c`, `tone-ipc4.c`.
  - Build-system dependency: `sof_llext_build` macro and `openmodules` library provided by the SOF build framework.
- **Integration role**:
  - From parent `src/audio/tone/CMakeLists.txt`, this path is used when `CONFIG_COMP_TONE=="m"` and `CONFIG_LLEXT` is set.
  - This is the modular/dynamic alternative to static module registration (`DECLARE_MODULE_ADAPTER` path in `tone-ipc4.c`).
- **Risks**:
  - IPC4-only selection here; IPC3 dynamic tone extension is not built via this file.
  - Build drift risk if `tone.c`/`tone-ipc4.c` interfaces change without corresponding manifest/topology updates.
- **Study notes**:
  - Verify how `openmodules` constrains ABI/versioning for `tone_interface`.
  - Confirm expected behavior on platforms that still use IPC3 pipelines.

---

### FILE: `sources/multimedia/sof/src/audio/tone/llext/llext.toml.h`

- **Purpose**: Generates module-manifest TOML content for the Tone LLEXT package by composing platform defaults plus tone module entry metadata.
- **Important symbols/config**:
  - `#include <tools/rimage/config/platform.toml>`: injects platform-level manifest scaffolding.
  - `#define LOAD_TYPE "2"`: overrides default `LOAD_TYPE` before including `../tone.toml`.
  - `#include "../tone.toml"`: imports `[[module.entry]]` for `TONE` (UUID, pin/mod config, instance count, etc.).
  - `[module] count = __COUNTER__`: emits final module count based on preprocessor counter progression.
- **Dependencies**:
  - `platform.toml` from rimage tooling.
  - `tone.toml` template, which defaults `LOAD_TYPE` to `"0"` unless overridden.
  - C preprocessor behavior (`__COUNTER__`) for entry counting.
- **Integration role**:
  - Acts as the manifest input layer for packaging the Tone loadable module, ensuring this variant uses load type `"2"` while reusing shared tone metadata.
- **Risks**:
  - `__COUNTER__` is include-order sensitive; adding/removing macro expansions can alter `count`.
  - Hardcoded `LOAD_TYPE` may become inconsistent with loader expectations if enum/semantics change upstream.
  - Relative include (`../tone.toml`) is layout-sensitive.
- **Study notes**:
  - Check rimage docs for exact meaning of `load_type="2"` in this firmware branch.
  - Validate final generated TOML during CI to catch `count` or include-order regressions early.

