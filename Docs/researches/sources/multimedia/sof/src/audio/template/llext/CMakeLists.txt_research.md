# Research: sources/multimedia/sof/src/audio/template/llext/CMakeLists.txt

Source group: `group-025818-c3f9722f44c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/template/llext/CMakeLists.txt`

**Purpose**
- Defines build rules for a loadable-extension module named `template_comp` in the SOF `template` area.

**Important symbols / configuration**
- `sof_llext_build("template_comp" ...)`: project-specific CMake helper for LLEXT module builds.
- `SOURCES`:
  - `../template.c`
  - `../template-generic.c`
  - `../template-ipc4.c`
- `LIB openmodules`: links against the `openmodules` library target.

**Dependencies**
- Build-time dependency on the SOF CMake function `sof_llext_build`.
- Source-level dependency on the three template component source files in the parent directory.
- Link dependency on `openmodules`.

**Integration role**
- Acts as the build entrypoint that packages the template component implementation into an LLEXT artifact (`template_comp`) for runtime loading.

**Risks / caveats**
- Relative paths (`../...`) are brittle if directory layout changes.
- IPC-specific source (`template-ipc4.c`) is always included here; conditional selection is not visible in this file.
- Behavior of `sof_llext_build` is opaque without inspecting its definition (flags, output format, signing/packing steps).

**Study notes**
- Next lookup targets: definition of `sof_llext_build`, and the `openmodules` target to understand ABI/link constraints.
- Verify whether IPC3/IPC4 variants are handled inside source code vs. CMake conditionals elsewhere.


### `sources/multimedia/sof/src/audio/template/llext/llext.toml.h`

**Purpose**
- Generates/assembles TOML module metadata for the template LLEXT component via preprocessor-assisted composition.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: imports platform TOML defaults/config.
- `#define LOAD_TYPE "2"`: sets load type before including component TOML; likely consumed by included TOML template/macros.
- `#include "../template_comp.toml"`: pulls component-specific metadata.
- TOML stanza:
  - `[module]`
  - `count = __COUNTER__`

**Dependencies**
- Depends on `tools/rimage/config/platform.toml` from the rimage tooling tree.
- Depends on `../template_comp.toml`.
- Uses C preprocessor macro `__COUNTER__` to emit a numeric value.

**Integration role**
- Bridges platform-level and component-level metadata into a final module manifest used during image/extension packaging for SOF.

**Risks / caveats**
- `LOAD_TYPE "2"` semantics are not self-documented here; incorrect value could affect loader behavior.
- `__COUNTER__` is order-sensitive and can change if includes/macros shift, potentially reducing manifest determinism.
- Mixing C preprocessor directives with TOML requires careful tooling assumptions; portability depends on the exact preprocessing pipeline.

**Study notes**
- Confirm meaning of load type `2` in rimage/SOF docs or related manifests.
- Inspect `template_comp.toml` to see which fields depend on `LOAD_TYPE`.
- Check where the preprocessed output is consumed to validate expectations for `[module].count`.

