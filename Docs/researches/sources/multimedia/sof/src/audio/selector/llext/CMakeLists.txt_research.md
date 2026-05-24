# Research: sources/multimedia/sof/src/audio/selector/llext/CMakeLists.txt

Source group: `group-025794-ef8b8c66445e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/selector/llext/CMakeLists.txt`

### Purpose
Defines a loadable-extension (`llext`) build target named `selector` for SOF audio selector functionality.

### Important symbols / configuration
- `sof_llext_build("selector" ...)`: SOF-specific CMake helper to package an LLEXT module.
- `SOURCES`:
  - `../selector.c`
  - `../selector_generic.c`
- `LIB openmodules`: links against `openmodules` library set.

### Dependencies
- Build-time dependency on SOF CMake infrastructure providing `sof_llext_build`.
- Source-level dependency on shared selector implementation files one directory up.
- Link dependency on `openmodules`.

### Integration role
This file is the module wiring point: it binds generic selector source files into an externally loadable module artifact (`selector`) rather than a built-in component.

### Risks / gotchas
- Relative paths (`../...`) are fragile if directory layout changes.
- Behavior of `sof_llext_build` and `openmodules` is opaque here; misconfiguration upstream can silently alter ABI/load behavior.
- If the same sources are built elsewhere with different flags, divergence risk exists.

### Study notes
- Inspect SOF’s definition of `sof_llext_build` to confirm output type, flags, and install/load path.
- Verify whether `selector.c` is compiled differently in LLEXT vs non-LLEXT builds.

---

## FILE: `sources/multimedia/sof/src/audio/selector/llext/llext.toml.h`

### Purpose
Composes module metadata/config for the selector LLEXT by layering platform config and selector-specific TOML content.

### Important symbols / configuration
- `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML settings.
- `#define LOAD_TYPE "2"`: sets module load type before including selector TOML.
- `#include "../selector.toml"`: pulls selector module metadata/template.
- TOML fragment:
  - `[module]`
  - `count = __COUNTER__` (preprocessor-generated unique/incrementing value).

### Dependencies
- Depends on rimage/platform TOML header availability.
- Depends on `../selector.toml` structure and use of `LOAD_TYPE`.
- Uses C preprocessor semantics (`__COUNTER__`) during TOML generation.

### Integration role
Acts as the LLEXT-specific TOML generation entrypoint, injecting load semantics and module count into selector metadata consumed by SOF image/build tooling.

### Risks / gotchas
- `LOAD_TYPE` is stringly-typed (`"2"`); meaning is not self-documenting in this file.
- `__COUNTER__` depends on include/expansion order; generated `count` can vary with preprocessing context.
- Tight coupling to external config paths (`platform.toml`, `selector.toml`) can break with refactors.

### Study notes
- Confirm what load type `2` maps to in SOF/rimage docs.
- Check how `count` is consumed (ordering, uniqueness requirements, reproducibility expectations).
- Review preprocessed output to ensure final TOML shape matches loader expectations.

