# Research: sources/multimedia/sof/src/audio/eq_fir/llext/CMakeLists.txt

Source group: `group-025753-9b31d2e77c90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/llext/CMakeLists.txt`

### Purpose
Build definition for an SOF LLEXT module named `eq_fir`, packaging FIR EQ implementation sources into a loadable extension.

### Important symbols / configuration
- `sof_llext_build("eq_fir" ...)`: project-specific CMake macro driving LLEXT artifact generation.
- `SOURCES`:
  - `../eq_fir_hifi3.c`
  - `../eq_fir_hifi2ep.c`
  - `../eq_fir_generic.c`
  - `../eq_fir.c`
  - `../eq_fir_ipc4.c`
- `LIB openmodules`: links against the `openmodules` library target.

### Dependencies
- Build-time dependency on SOF’s CMake function `sof_llext_build`.
- Source-level dependency on multiple architecture/platform variants (`hifi3`, `hifi2ep`, `generic`) plus common and IPC4 logic.
- Link-time dependency on `openmodules`.

### Integration role
Acts as the LLEXT build entrypoint for FIR EQ in the audio pipeline stack, aggregating variant implementations and IPC4 integration into one module binary.

### Risks
- Multi-implementation source inclusion can cause symbol overlap or dead code if variant selection is not controlled correctly elsewhere.
- Hardcoded relative paths (`../...`) are fragile under directory refactors.
- `openmodules` ABI or interface drift could break extension linkage/runtime load.

### Study notes
- Locate `sof_llext_build` definition to understand output format, install path, and per-arch selection behavior.
- Verify how runtime chooses among `hifi3`/`hifi2ep`/`generic` implementations.
- Check whether `eq_fir_ipc4.c` introduces protocol-conditional compile flags or runtime branching.

---

## FILE: `sources/multimedia/sof/src/audio/eq_fir/llext/llext.toml.h`

### Purpose
Preprocessed TOML fragment that composes module metadata for the `eq_fir` LLEXT image/config generation flow.

### Important symbols / configuration
- `#include <tools/rimage/config/platform.toml>`: pulls platform-level TOML defaults/settings.
- `#define LOAD_TYPE "2"`: sets load type before including module TOML; likely consumed by `eq_fir.toml`.
- `#include "../eq_fir.toml"`: injects EQ FIR module-specific TOML fields.
- `[module]`
  - `count = __COUNTER__`: emits a preprocessor-generated numeric value.

### Dependencies
- Depends on rimage config include path and availability of `platform.toml`.
- Depends on `../eq_fir.toml` structure expecting `LOAD_TYPE` macro.
- Depends on C preprocessor behavior for `__COUNTER__`.

### Integration role
Serves as a composition layer between generic platform metadata and module-specific TOML, likely feeding SOF image packaging (rimage) for loadable modules.

### Risks
- `LOAD_TYPE` as string literal may be brittle if downstream expects numeric TOML type.
- `__COUNTER__` value depends on include/expansion order; non-determinism risk if preprocessing context changes.
- Tight coupling to relative include path and rimage config layout.

### Study notes
- Inspect `eq_fir.toml` to confirm how `LOAD_TYPE` is consumed.
- Verify rimage preprocessing pipeline to understand determinism requirements for `count`.
- Compare with other `llext.toml.h` files to validate whether `LOAD_TYPE "2"` and `[module].count` patterns are standard.

