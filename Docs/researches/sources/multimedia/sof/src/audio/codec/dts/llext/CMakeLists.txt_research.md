# Research: sources/multimedia/sof/src/audio/codec/dts/llext/CMakeLists.txt

Source group: `group-025741-b9f173a79402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/codec/dts/llext/CMakeLists.txt`

### Purpose
Build-time selector for DTS codec loadable extension (`llext`) in SOF, choosing either a stub implementation or a modular linked implementation.

### Important symbols / configuration
- `CONFIG_DTS_CODEC_STUB`: Enables stub build path.
- `CONFIG_DTS_CODEC STREQUAL "m"`: Enables module-style build with external libs.
- `sof_llext_build("dts" ...)`: Core macro creating the DTS extension target.
- `dts_llext_lib`: Target receiving private include dirs in stub mode.
- Hard fail path: `message(FATAL_ERROR "...")` for unsupported config combinations.

### Dependencies
- Source files:
  - `../dts.c` (always in active branches)
  - `../dts_stub.c` (stub-only)
- Include paths:
  - Relative: `../../../../../third_party/include` (stub path)
  - `${sof_top_dir}/third_party/include` (module path)
- Linked libs in module path:
  - `dts-sof-interface-i32`, `m`, `c`, `gcc`
- External lib directory:
  - `${sof_top_dir}/third_party/lib/`

### Integration role
Acts as the DTS llext build gate in the codec tree, mapping Kconfig-style flags to concrete extension artifacts and external linkage requirements.

### Risks
- Path fragility: mixture of deep relative include path vs `${sof_top_dir}` style.
- Config brittleness: any non-stub, non-`"m"` value aborts build.
- Toolchain/lib assumptions: explicit `c`/`gcc` linking may be environment-sensitive.
- No fallback for static/built-in DTS mode in this file.

### Study notes
- Trace where `CONFIG_DTS_CODEC*` values are defined (likely Kconfig/CMake bridge).
- Inspect `sof_llext_build` macro behavior to confirm target naming/output.
- Verify availability/version expectations of `dts-sof-interface-i32` in `third_party/lib`.

---

## FILE: `sources/multimedia/sof/src/audio/codec/dts/llext/llext.toml.h`

### Purpose
Composes module metadata/config for DTS llext image generation by combining platform defaults with DTS-specific TOML content.

### Important symbols / configuration
- `#include <tools/rimage/config/platform.toml>`: pulls platform-level TOML baseline.
- `#define LOAD_TYPE "2"`: sets load type before DTS TOML inclusion.
- `#include "../dts.toml"`: injects DTS codec module config.
- `[module]` with `count = __COUNTER__`: emits a compile-time counter value for module count/indexing.

### Dependencies
- rimage config header path (`tools/rimage/config/platform.toml`).
- DTS local TOML fragment (`../dts.toml`).
- Preprocessor support for `__COUNTER__`.

### Integration role
Bridge file used in preprocessing to generate final TOML for DTS extension packaging/loading semantics in firmware tooling.

### Risks
- `LOAD_TYPE "2"` meaning is implicit here; semantic mismatch risk if tooling expectations change.
- `__COUNTER__` is order-dependent and may vary with include structure changes.
- Tight coupling to preprocessing pipeline; nonstandard TOML+CPP flow can be hard to debug.

### Study notes
- Check rimage docs/scripts for valid `LOAD_TYPE` values and meaning of `"2"`.
- Inspect generated TOML artifact to confirm `[module].count` usage downstream.
- Compare with other codec `llext.toml.h` files for consistency patterns.

