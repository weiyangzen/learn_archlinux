# Research: sources/multimedia/sof/src/audio/mfcc/llext/CMakeLists.txt

Source group: `group-025766-33d38cb62866`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/mfcc/llext/CMakeLists.txt`

### Purpose
Builds the MFCC logic as an SOF LLEXT module named `"mfcc"` using `sof_llext_build(...)`.

### Important symbols / configuration
- `sof_llext_build("mfcc" ...)`: build-system macro for creating a loadable extension module.
- `SOURCES`:
  - `../mfcc.c`
  - `../mfcc_setup.c`
  - `../mfcc_common.c`
  - `../mfcc_generic.c`
  - `../mfcc_hifi3.c`
  - `../mfcc_hifi4.c`
- `LIB openmodules`: links against `openmodules` library target.

### Dependencies
- SOF CMake infrastructure that provides `sof_llext_build`.
- MFCC source files in the parent directory.
- `openmodules` target availability in the broader build graph.

### Integration role
Acts as the LLEXT packaging point for MFCC code, combining generic and HiFi-optimized implementations into one extension artifact that can be loaded by SOF runtime/module mechanisms.

### Risks
- Relative source paths (`../...`) are fragile if directory layout changes.
- Including both generic and arch-specific (`hifi3`, `hifi4`) code in one module may rely on compile-time guards; misconfiguration could produce dead code or wrong path selection.
- Build will fail if `openmodules` is renamed/removed upstream.

### Study notes
- Locate `sof_llext_build` definition to confirm produced artifact type and load metadata flow.
- Check how runtime selects between `mfcc_generic`, `mfcc_hifi3`, and `mfcc_hifi4` code paths.
- Verify whether this module is always built or gated by platform/Kconfig options elsewhere.

---

## FILE: `sources/multimedia/sof/src/audio/mfcc/llext/llext.toml.h`

### Purpose
Generates TOML module metadata for MFCC LLEXT by composing platform config plus MFCC-specific TOML settings.

### Important symbols / configuration
- `#include <tools/rimage/config/platform.toml>`: imports platform TOML baseline.
- `#define LOAD_TYPE "2"`: sets load type before including MFCC TOML (likely consumed as a macro in the included TOML template).
- `#include "../mfcc.toml"`: pulls MFCC module descriptor content.
- `[module]` / `count = __COUNTER__`: emits module section with a preprocessor-generated counter value.

### Dependencies
- `tools/rimage/config/platform.toml` include path and preprocessing flow.
- `../mfcc.toml` template file and expected macro contract (`LOAD_TYPE`).
- Preprocessor behavior for `__COUNTER__`.

### Integration role
Bridges build-time preprocessing and rimage metadata generation so the MFCC LLEXT gets correct platform-aware TOML descriptors for packaging/loading.

### Risks
- `LOAD_TYPE` as a string literal (`"2"`) is convention-sensitive; mismatch with consumer expectations could break loading semantics.
- `__COUNTER__` depends on preprocessing order; adding/removing macro expansions may alter `count`, potentially affecting deterministic metadata.
- Relative include to `../mfcc.toml` is layout-sensitive.

### Study notes
- Inspect `mfcc.toml` to confirm how `LOAD_TYPE` is consumed and what `"2"` means semantically.
- Track where generated TOML is consumed (likely `rimage`) to validate required `[module].count` behavior.
- Check if deterministic build requirements exist for module count values across builds.

