# Research: sources/multimedia/sof/src/audio/src/llext/CMakeLists.txt

Source group: `group-025809-10bac3d85f45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/src/llext/CMakeLists.txt`

**Purpose**
- Defines how the SRC (sample rate conversion) LLEXT module is built in SOF audio tree.
- Selects source file set conditionally based on `CONFIG_COMP_SRC_LITE`.

**Important symbols / configuration**
- `if(CONFIG_COMP_SRC_LITE) ... else() ... endif()`: feature gate for including lightweight SRC implementation.
- `sof_llext_build("src" ...)`: build macro for an extension module named `src`.
- `LIB openmodules`: links/targets the `openmodules` library set.
- Source delta by config:
  - Always includes: `src_hifi2ep.c`, `src_generic.c`, `src_hifi3.c`, `src_hifi4.c`, `src_hifi5.c`, `src.c`, `src_common.c`, `src_ipc4.c`
  - Lite-only addition: `src_lite.c`

**Dependencies**
- CMake function/macro `sof_llext_build` must be defined by higher-level SOF build scripts.
- Depends on `CONFIG_COMP_SRC_LITE` Kconfig/CMake config plumbing.
- Depends on sibling SRC implementation files in `../`.

**Integration role**
- Acts as LLEXT-specific build manifest for SRC component variants.
- Bridges global config (`CONFIG_COMP_SRC_LITE`) to concrete compiled objects in the external/loadable module build.

**Risks**
- Source list duplication across branches can drift (non-lite and lite blocks mostly repeated).
- If new common SRC files are added later, maintainers must update both branches or builds diverge unintentionally.
- Mis-set `CONFIG_COMP_SRC_LITE` may silently change runtime behavior/performance footprint.

**Study notes**
- Compare with non-LLEXT SRC CMake files to verify consistency in file inclusion.
- Consider refactor to a shared list + conditional append of `src_lite.c` to reduce maintenance risk.

---

## FILE: `sources/multimedia/sof/src/audio/src/llext/llext.toml.h`

**Purpose**
- Preprocessor-driven TOML composition header for the SRC LLEXT module metadata/config.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: injects platform-level TOML definitions first.
- `#define LOAD_TYPE "2"`: sets module load type before including SRC TOML content.
- `#include "../src.toml"`: pulls SRC module TOML template/body.
- `[module]` + `count = __COUNTER__`: emits/overrides module section with a compile-time counter value.

**Dependencies**
- Requires `platform.toml` in rimage config include path.
- Requires `../src.toml` template file.
- Relies on preprocessor semantics (`__COUNTER__`) and TOML generation pipeline in SOF tooling.

**Integration role**
- Provides LLEXT-flavored TOML by combining platform defaults, load-type override, and SRC module template.
- Likely consumed by packaging/signing tooling (e.g., rimage flow) to produce module descriptors.

**Risks**
- `LOAD_TYPE "2"` is magic-value style; meaning must stay synchronized with loader expectations.
- `__COUNTER__` behavior depends on include/expansion order; unexpected includes could alter module count value.
- Generated TOML correctness is sensitive to include ordering and macro side effects.

**Study notes**
- Trace where `LOAD_TYPE` values are defined/documented to map `"2"` to loader behavior.
- Inspect final preprocessed TOML output in build artifacts to confirm `[module].count` and section merge behavior.

