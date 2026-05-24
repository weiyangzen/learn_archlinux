# Research: sources/multimedia/sof/src/probe/llext/CMakeLists.txt

Source group: `group-026085-16c43595d705`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/probe/llext/CMakeLists.txt`

**Purpose**
- Declares a lightweight extension (`llext`) build target named `"probe"` for the SOF probe component.

**Important symbols / configuration**
- `sof_llext_build("probe" SOURCES ../probe.c)`
- Target name: `"probe"`.
- Source file: `../probe.c` (shared/parent probe implementation reused for llext build).

**Dependencies**
- Relies on CMake function/macro `sof_llext_build(...)` being defined by the broader SOF build system.
- Depends on existence and compatibility of `src/probe/probe.c` relative path.

**Integration role**
- Bridges core probe implementation into the llext pipeline without duplicating source.
- Indicates probe functionality can be packaged/loaded as an extension module variant.

**Risks**
- Relative path coupling (`../probe.c`) can break if directory layout changes.
- Behavior depends on `sof_llext_build` semantics outside this file; changes there may silently alter output/module properties.

**Study notes**
- Find definition of `sof_llext_build` to understand produced artifact type, flags, and install/load metadata.
- Compare with other `src/*/llext/CMakeLists.txt` files for consistent module patterns.

---

### `sources/multimedia/sof/src/probe/llext/llext.toml.h`

**Purpose**
- Generates llext module TOML configuration content for the probe module via preprocessor-driven composition.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML defaults/settings.
- `#define LOAD_TYPE "2"`: sets load-type macro before including probe-specific TOML.
- `#include "../probe.toml"`: pulls shared probe TOML template/config.
- `[module]` + `count = __COUNTER__`: appends module section with compile-time counter value.

**Dependencies**
- Preprocessor include path must resolve `tools/rimage/config/platform.toml`.
- Depends on `../probe.toml` format expecting/using `LOAD_TYPE`.
- Uses compiler macro `__COUNTER__` support.

**Integration role**
- Acts as llext-specific TOML assembly layer combining platform defaults + probe config + module instance metadata.
- Likely consumed by SOF/rimage tooling to package/sign/describe module load behavior.

**Risks**
- `LOAD_TYPE "2"` is opaque here; incorrect value could misclassify load behavior.
- `__COUNTER__` can vary with include/expansion order, which may affect determinism if `count` is expected stable.
- Hidden coupling to included TOML fragments makes local intent less explicit.

**Study notes**
- Inspect `probe.toml` to confirm how `LOAD_TYPE` is interpreted.
- Check rimage/platform TOML schema docs for meaning of load type `"2"` and `[module].count` expectations.
- Verify whether deterministic build requirements constrain use of `__COUNTER__`.

