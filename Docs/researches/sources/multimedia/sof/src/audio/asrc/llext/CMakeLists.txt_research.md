# Research: sources/multimedia/sof/src/audio/asrc/llext/CMakeLists.txt

Source group: `group-025737-6aea56fdead5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/asrc/llext/CMakeLists.txt`

**Purpose**
Build-script entry for an ASRC loadable extension (`llext`) module named `asrc`.

**Important symbols / configuration**
- `sof_llext_build("asrc" ...)`: project macro invoking LLEXT build flow.
- `SOURCES`:
  - `../asrc.c`
  - `../asrc_farrow_hifi3.c`
  - `../asrc_farrow_hifi5.c`
  - `../asrc_farrow.c`
  - `../asrc_farrow_generic.c`
  - `../asrc_ipc4.c`
- `LIB openmodules`: links against `openmodules` library.

**Dependencies**
- Depends on build-system macro `sof_llext_build` (defined elsewhere in SOF build infrastructure).
- Pulls ASRC implementation sources from parent directory.
- Requires `openmodules` target availability.

**Integration role**
- Packages core ASRC + Farrow variants + IPC4-facing code into one loadable module artifact (`asrc`), rather than only static inclusion.

**Risks / gotchas**
- Relative paths (`../...`) are fragile if directory layout changes.
- Including both HiFi-specific and generic Farrow sources can create architecture/selection complexity if guards are misconfigured.
- `openmodules` linkage is a hard dependency; missing/renamed target breaks build.

**Study notes**
- Next step: inspect `sof_llext_build` definition to confirm output type, install path, and per-arch filtering.
- Check each listed source for compile-time feature gates to understand runtime/target selection between `hifi3`, `hifi5`, and generic paths.

---

## `sources/multimedia/sof/src/audio/asrc/llext/llext.toml.h`

**Purpose**
Generates module TOML metadata for the ASRC LLEXT module by composing platform config and ASRC module config.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML definitions.
- `#define LOAD_TYPE "2"`: sets module load type before including ASRC TOML.
- `#include "../asrc.toml"`: imports ASRC-specific TOML template/content.
- `[module]` + `count = __COUNTER__`: emits module count using preprocessor counter.

**Dependencies**
- Depends on rimage platform TOML header path and preprocessing pipeline.
- Depends on `../asrc.toml` content and its use of `LOAD_TYPE`.
- Uses C preprocessor macro `__COUNTER__` during TOML generation.

**Integration role**
- Acts as an LLEXT-specific TOML wrapper that parameterizes base ASRC metadata (notably load type) for firmware image/module packaging.

**Risks / gotchas**
- `LOAD_TYPE` semantic is opaque here; incorrect value may affect loading behavior.
- `__COUNTER__` depends on expansion order; could be brittle if multiple module blocks/macros are introduced.
- Generated TOML correctness depends on include ordering (platform first, then ASRC).

**Study notes**
- Verify how `LOAD_TYPE "2"` is interpreted in SOF/rimage docs or nearby templates.
- Inspect `asrc.toml` to see which fields are overridden or derived by this wrapper.
- Confirm whether `[module].count` is expected to be unique per translation unit or fixed per module class.

