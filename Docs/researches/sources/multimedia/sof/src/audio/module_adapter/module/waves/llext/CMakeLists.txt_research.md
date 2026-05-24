# Research: sources/multimedia/sof/src/audio/module_adapter/module/waves/llext/CMakeLists.txt

Source group: `group-025779-f9b639a921a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/module_adapter/module/waves/llext/CMakeLists.txt`

### Purpose
Defines how the `waves` low-level extension (`llext`) module is built, with a strict config gate.

### Important Symbols / Configuration
- `CONFIG_WAVES_CODEC_STUB`: build-time condition controlling whether this module can be built.
- `sof_llext_build("waves" ...)`: build macro invocation for producing the `waves` extension artifact.
- Source list under stub mode:
  - `../waves.c`
  - `../maxx_stub.c`
- `message(FATAL_ERROR "...")`: hard stop when non-stub linking path is selected but unsupported.

### Dependencies
- Depends on CMake logic/macros that provide `sof_llext_build`.
- Depends on parent-directory sources `waves.c` and `maxx_stub.c`.
- Implicitly depends on Kconfig/CMake config propagation for `CONFIG_WAVES_CODEC_STUB`.

### Integration Role
- Acts as the build integration point for the `waves` llext module under stub codec mode.
- Explicitly blocks non-stub builds, signaling that real library-link support is not yet implemented in this path.

### Risks
- Non-stub configurations will fail the build by design.
- Error path indicates incomplete integration; downstream users may assume `waves` support exists when only stub mode is wired.
- Relative source paths (`../...`) are brittle if directory structure changes.

### Study Notes
- Trace where `CONFIG_WAVES_CODEC_STUB` is defined/enabled to understand when this module is reachable.
- Locate `sof_llext_build` definition to confirm produced target type/artifact naming.
- If extending beyond stub mode, this file is the required insertion point for real library link logic.

---

## `sources/multimedia/sof/src/audio/module_adapter/module/waves/llext/llext.toml.h`

### Purpose
Composes module metadata/config for the `waves` llext using preprocessor-assisted TOML inclusion.

### Important Symbols / Configuration
- `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML definitions/macros.
- `#define LOAD_TYPE "2"`: sets load type before including module TOML content.
- `#include "../waves.toml"`: pulls shared `waves` module TOML fragment.
- `[module]`
  - `count = __COUNTER__`: assigns a compile-time-generated counter value.

### Dependencies
- Depends on:
  - `tools/rimage/config/platform.toml`
  - `../waves.toml`
- Depends on preprocessor support in the TOML generation pipeline.

### Integration Role
- Bridges platform TOML config and module-specific TOML for llext packaging/loading metadata.
- `LOAD_TYPE` define likely parameterizes behavior inside included TOML content.

### Risks
- `__COUNTER__` is translation-unit/preprocessor-order sensitive; value stability may vary with include ordering.
- `LOAD_TYPE` is a string literal macro (`"2"`); misuse/mismatch with expected numeric semantics in tooling could cause subtle config issues.
- Tight coupling to include paths and preprocessing pipeline; path/tool changes can break metadata generation.

### Study Notes
- Inspect `waves.toml` to see where `LOAD_TYPE` is consumed and what `"2"` semantically maps to.
- Verify how `[module].count` is interpreted by downstream rimage/module loaders.
- Confirm whether deterministic outputs are required; if yes, assess whether `__COUNTER__` is acceptable.

